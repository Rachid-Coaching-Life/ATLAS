"""Local voice agenda. Sensitive operations are bound to a single next turn."""
from contextlib import closing
from datetime import datetime, timedelta
import re
import sqlite3
import time

from ..config import get_config_path


def display_text(text):
    """Mask sensitive turns in voice status messages."""
    if re.search(r"\b(?:courriels?|e?mails?|confirme|agenda|rendez[- ]vous|rappels?|échéance|priorité|projet)\b",
                 text, re.I):
        return "[demande privée]"
    return text


def clean(text):
    return re.sub(r"^atlas[ ,]+", "", text.strip(), flags=re.I).removesuffix(".").removesuffix("!").strip()


def agenda():
    root = get_config_path().parent
    root.mkdir(exist_ok=True, parents=True)
    db = sqlite3.connect(root / "atlas-agenda.sqlite3", timeout=2)
    db.execute("CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY AUTOINCREMENT, "
               "kind TEXT, title TEXT, starts TEXT, removed INTEGER DEFAULT 0)")
    return db


def when(text):
    return datetime.strptime(text, "%d/%m/%Y à %H:%M").isoformat(timespec="minutes")


def show(row):
    number, kind, title, starts = row
    return f"{kind} numéro {number}, {title}, le {datetime.fromisoformat(starts):%d/%m/%Y à %H:%M}"


def summary(db, manager, brief):
    now = datetime.now()
    start = now.date().isoformat()
    end = (now.date() + timedelta(days=1 if brief else 30)).isoformat()
    rows = db.execute("SELECT id,kind,title,starts FROM events WHERE removed=0 "
                      "AND starts>=? AND starts<? ORDER BY starts LIMIT 6", (start, end)).fetchall()
    parts = [f"Nous sommes le {now:%d/%m/%Y}, il est {now:%H:%M}."]
    parts.extend(show(row) + "." for row in rows[:5])
    if not rows:
        parts.append("Aucune entrée locale aujourd’hui." if brief else "Agenda local vide sur trente jours.")
    if len(rows) > 5:
        parts.append("D’autres entrées suivent.")
    if brief and manager:
        active = sum(t.status.value in ("queued", "running") for t in manager.list_tasks())
        parts.append(f"Tâches en attente ou en cours : {active}.")
    return " ".join(parts)


def confirm(owner, phrase, pending):
    deadline, expected, action = pending
    if time.monotonic() >= deadline or phrase.casefold().replace("'", "’") != expected:
        return "Action annulée."
    return action()


def respond(owner, text, manager):
    phrase = clean(text)
    key = phrase.casefold()
    pending = getattr(owner, "_atlas_pending", None)
    owner._atlas_pending = None
    if pending:
        return confirm(owner, phrase, pending)
    if key.startswith("je confirme"):
        return "Aucune action en attente."
    if key in ("explique-moi cette erreur", "explique moi cette erreur",
               "analyse ce qui est affiché", "aide-moi à comprendre cette fenêtre",
               "aide moi à comprendre cette fenêtre"):
        from ..tools.builtin.screenshot import explain_window
        return explain_window()
    if key == "exporte mon agenda":
        owner._atlas_pending = time.monotonic() + 40, "je confirme l’export", export_calendar
        return "Exporter toutes vos entrées locales dans un fichier ? Dites je confirme l’export."
    if re.match(r"(?:efface|supprime|vide|purge) (?:tout|tous|toutes|définitivement|la corbeille)", key):
        return "Cette opération globale ou définitive est bloquée."
    from . import mailbox
    mail = mailbox.handle(owner, phrase)
    if mail is not None:
        return mail
    brief = key in ("mon briefing", "fais-moi un briefing", "mon brief", "ma journée")
    consult = key in ("mon agenda", "mes rendez-vous", "consulte mon agenda")
    create = re.fullmatch(r"(?:ajoute|crée) (?:un |une )?(rendez-vous|rappel|priorité|échéance|projet) "
                          r"([^;\r\n]{1,100}) le (.+)", phrase, re.I)
    change = re.fullmatch(r"(?:déplace|modifie) (?:le )?rendez-vous (?:numéro )?(\d{1,9}) au (.+)", key)
    remove = re.fullmatch(r"supprime (?:le )?(?:rendez-vous|rappel|entrée) (?:numéro )?(\d{1,9})", key)
    if not any((brief, consult, create, change, remove)):
        if re.match(r"(supprime|efface|annule|déplace|modifie|ajoute|crée) .*?(rendez-vous|agenda|rappel)", key):
            return "Demande imprécise. Agenda inchangé."
        return None
    with closing(agenda()) as db, db:
        if brief or consult:
            result = summary(db, manager, brief)
            if brief and mailbox.enabled():
                result += " " + mailbox.handle(owner, "mes mails importants")
            return result
        if create:
            kind, title, date = create.groups()
            starts = when(date)
            cursor = db.execute("INSERT INTO events(kind,title,starts) VALUES(?,?,?)",
                                (kind.casefold(), title, starts))
            return "Enregistré dans votre agenda local. " + show((cursor.lastrowid, kind, title, starts))
        number = int((change or remove)[1])
        row = db.execute("SELECT id,kind,title,starts FROM events WHERE id=? AND removed=0",
                         (number,)).fetchone()
        if not row or (change and row[1] != "rendez-vous"):
            return "Entrée locale introuvable."
        starts = when(change[2]) if change else row[3]
        verb = "déplacement" if change else "suppression"
        expected = f"je confirme la {verb} {number}" if remove else f"je confirme le {verb} {number}"

        def apply():
            with closing(agenda()) as conn, conn:
                updated = conn.execute("UPDATE events SET starts=?, removed=? WHERE id=? AND "
                                       "kind=? AND title=? AND starts=? AND removed=0",
                                       (starts, int(bool(remove)), *row))
                if updated.rowcount != 1:
                    return "Entrée modifiée entre-temps. Action annulée."
                return "Agenda local mis à jour."

        owner._atlas_pending = (time.monotonic() + 40, expected, apply)
        destination = f" au {change[2]}" if change else ""
        return f"Confirmez le changement de {show(row)}{destination}. Dites exactement {expected}."


def private_reply(owner, text, manager):
    try:
        return respond(owner, text, manager)
    except (ValueError, sqlite3.Error, OSError):
        return "Opération indisponible. Vérifiez votre agenda et la date au format jour/mois/année à heure:minutes."


def _fold(line):
    """Fold iCalendar content at 75 UTF-8 octets without splitting code points."""
    current = ""
    for char in line:
        if len((current + char).encode()) > 75:
            yield current
            current = " "
        current += char
    yield current


def export_calendar():
    from datetime import timezone
    import uuid

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//ATLAS//Agenda//FR"]
    with closing(agenda()) as db:
        rows = db.execute("SELECT id,kind,title,starts FROM events WHERE removed=0 ORDER BY starts")
        for number, kind, title, starts in rows:
            summary_text = f"{kind} - {title}".replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;")
            summary_text = " ".join(summary_text.splitlines())
            date = datetime.fromisoformat(starts).strftime("%Y%m%dT%H%M%S")
            lines.extend(["BEGIN:VEVENT", f"UID:atlas-{number}-{date}@localhost",
                          "DTSTAMP:" + stamp, "DTSTART:" + date, "SUMMARY:" + summary_text])
            if kind == "rappel":
                lines.extend(["BEGIN:VALARM", "TRIGGER:PT0S", "ACTION:DISPLAY",
                              "DESCRIPTION:" + summary_text, "END:VALARM"])
            lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")
    data = "".join(part + "\r\n" for line in lines for part in _fold(line)).encode()
    file = get_config_path().parent / f"atlas-{uuid.uuid4().hex}.ics"
    with file.open("xb") as stream:
        stream.write(data)
    if file.read_bytes() != data:
        return "Export non vérifié."
    return "Fichier iCalendar vérifié dans le dossier de configuration ATLAS."

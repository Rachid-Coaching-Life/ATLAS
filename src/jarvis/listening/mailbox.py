"""Opt-in IMAP and SMTP over TLS. Mail is never passed to a model."""
from contextlib import contextmanager
from email import policy
from email.message import EmailMessage
from email.parser import BytesParser
import imaplib
import os
import re
import secrets
import smtplib
import ssl
import time


def enabled():
    return os.getenv("ATLAS_MAIL_ENABLED") == "1"


@contextmanager
def inbox(write=False):
    with imaplib.IMAP4_SSL(os.environ["ATLAS_IMAP_HOST"], ssl_context=ssl.create_default_context(),
                           timeout=8) as client:
        client.login(os.environ["ATLAS_MAIL_USER"], os.environ["ATLAS_MAIL_PASSWORD"])
        if client.select("INBOX", readonly=not write)[0] != "OK":
            raise ValueError
        version = client.response("UIDVALIDITY")[1][0]
        if not version or not version.isdigit():
            raise ValueError
        yield client, version


def request(client, *args):
    status, data = client.uid(*args)
    if status != "OK":
        raise ValueError
    return data


def fetch(client, uid, headers=False):
    part = "HEADER.FIELDS (SUBJECT FROM)" if headers else ""
    data = request(client, "FETCH", uid, f"(BODY.PEEK[{part}]<0.65536>)")
    raw = next(item[1] for item in data if isinstance(item, tuple))
    return BytesParser(policy=policy.default).parsebytes(raw)


def subject(msg):
    return " ".join(str(msg.get("Subject", "sans objet")).split())[:100]


def send(address, recipient, title, body):
    message = EmailMessage()
    message["From"], message["To"], message["Subject"] = address, recipient, "Re: " + title
    message.set_content(body)
    with smtplib.SMTP_SSL(os.environ["ATLAS_SMTP_HOST"], 465, timeout=8,
                          context=ssl.create_default_context()) as server:
        server.login(address, os.environ["ATLAS_MAIL_PASSWORD"])
        if server.send_message(message):
            raise ValueError
    return "Réponse acceptée par le serveur de courrier."


def handle(owner, phrase):
    key = phrase.casefold()
    important = key in ("mes mails importants", "mes courriels importants")
    listing = important or key in ("mes mails", "mes courriels")
    match = re.fullmatch(r"(lis le|archive le|supprime le|réponds au) (?:mail|courriel) "
                         r"(?:numéro )?([1-5])(?: avec (.{1,800}))?", phrase, re.I)
    if not listing and not match:
        if re.match(r"(?:envoie|supprime|archive|réponds|lis) .*\b(?:mail|courriel)s?\b", key):
            return "Demande de courrier imprécise. Aucune action."
        return None
    if not enabled():
        return "Messagerie désactivée."
    try:
        account = (os.environ["ATLAS_MAIL_USER"], os.environ["ATLAS_IMAP_HOST"])
        if listing:
            owner._atlas_messages = None
            with inbox() as (client, version):
                ids = request(client, "SEARCH", None, "FLAGGED" if important else "ALL")[0].split()[-5:][::-1]
                titles = [subject(fetch(client, uid, True)) for uid in ids]
            owner._atlas_messages = account, version, ids, time.monotonic() + 180
            label = "Messages marqués importants" if important else "Derniers messages"
            return f"{label} : " + (" ; ".join(f"{i}. {s}" for i, s in enumerate(titles, 1)) or "aucun.")
        saved = getattr(owner, "_atlas_messages", None)
        verb, number, body = match.groups()
        verb = verb.casefold()
        if not saved or saved[0] != account or saved[3] <= time.monotonic() or int(number) > len(saved[2]):
            return "Demandez d’abord la liste de vos mails."
        if (verb == "réponds au") != bool(body):
            return "Commande de courrier incomplète."
        uid = saved[2][int(number) - 1]
        with inbox() as (client, version):
            if version != saved[1]:
                return "Liste périmée."
            msg = fetch(client, uid)
        if verb == "lis le":
            plain = msg.get_body(preferencelist=("plain",))
            return "Contenu du message. " + (" ".join(plain.get_content().split())[:700]
                                              if plain else "Texte brut indisponible.")
        code = str(1000 + secrets.randbelow(9000))
        expected = "je confirme " + code
        if body:
            sender = msg["From"]
            if sender.defects or len(sender.addresses) != 1:
                return "Expéditeur ambigu."
            recipient = sender.addresses[0].addr_spec
            if not re.fullmatch(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}", recipient):
                return "Adresse invalide."
            title = subject(msg)
            preview = f"Brouillon pour {recipient}. {body}"

            def execute():
                return send(account[0], recipient, title, body)
        else:
            folder = "Archive" if verb == "archive le" else "Trash"
            preview = f"Déplacement du message {number} vers {folder}. Objet : {subject(msg)}"

            def execute():
                with inbox(write=True) as (client, current):
                    if version != current:
                        return "Liste périmée."
                    if request(client, "SEARCH", None, "UID", uid)[0].split() != [uid]:
                        return "Message introuvable."
                    request(client, "MOVE", uid, folder)
                    if request(client, "SEARCH", None, "UID", uid)[0].split():
                        return "Déplacement non vérifié."
                owner._atlas_messages = None
                return "Le message a quitté la boîte de réception."

        def guarded():
            if not enabled() or account != (os.getenv("ATLAS_MAIL_USER"), os.getenv("ATLAS_IMAP_HOST")):
                return "Compte modifié. Action annulée."
            try:
                return execute()
            except Exception:
                return "Résultat non vérifié. Consultez votre messagerie avant de réessayer."

        owner._atlas_pending = time.monotonic() + 40, expected, guarded
        return preview + ". Pour valider, dites exactement " + expected + "."
    except Exception:
        return "Messagerie indisponible. Vérifiez la configuration et la connexion."

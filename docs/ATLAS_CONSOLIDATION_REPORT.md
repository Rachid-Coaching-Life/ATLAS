# Consolidation d’ATLAS pour le GTR7

**État du lot** — Qualification partielle. Ne pas remplacer une installation stable sur la seule foi des tests simulés. Le taux de disponibilité fonctionnelle n’est pas établi.

## Périmètre et sauvegarde

Branche exclusive [develop-atlas](https://github.com/Rachid-Coaching-Life/ATLAS/tree/develop-atlas). Référence initiale `0958f990315431a51d417373f0117e13963798e8`, clone propre de 701 fichiers dont 344 sous tests, 172 sous src et 38 spécifications. La branche main a été relevée à `f2b7e375be1579133bea4aa1306e09473f9c9a0b`. Ni les autres copies de travail, ni Révision-TSSR, ni la source complémentaire n’ont été modifiés. Le tag local `backup-atlas-0958f99` et le bundle vérifié couvrent l’historique Git initial. Ils ne sauvegardent pas le profil utilisateur. Chaque arbre préparé via GitHub a été comparé au SHA de l’arbre local. Les identifiants de commits diffèrent car le connecteur recrée les métadonnées.

## Diagnostic

- Le gestionnaire de tâches sait déjà traiter le diagnostic système, les inventaires et la lecture privée de PDF. Il lui manquait une liste fermée de cibles Windows. L’outil de capture reposait sur screencapture et signalait un succès sans texte.
- Le listener utilisait encore Jarvis comme valeur de secours. Des commandes privées apparaissaient dans les diagnostics. Une branche de conversation tutoyait l’utilisateur. Le message de démarrage divergeait de la spécification. La collecte concaténait parfois une nouvelle adresse ou une mention à la demande précédente.
- Les chemins historiques, noms de classes, identifiants IPC et imports jarvis sont nécessaires à la compatibilité. Le graphe, la base SQLite, la gestion PDF, le robot, le HUD, Qt, Piper, Whisper et la synchronisation labiale sont conservés. Le maintien de ces fichiers ne prouve pas leur bon fonctionnement sur matériel.
- Inventaire automatisé et lecture ciblée des règles, spécifications, sources et tests. Analyse syntaxique des modules Python et des dix références complètes. La revue humaine ligne par ligne et la preuve d’inutilité des prototypes ou dépendances restent incomplètes. Aucun fichier strictement identique de plus de 100 octets détecté par SHA-256 dans ATLAS. Aucune suppression. Aucune dépendance Python ajoutée ou retirée. Le contrôle par motifs de clés privées, jetons GitHub classiques et clés AWS a signalé un fichier de tests de masquage. Aucun fichier suivi .env, .pem, .key, .db ou .sqlite repéré. Ces contrôles ne couvrent ni tous les secrets ni tout l’historique.
- Gemma 4 E4B et E2B figurent dans la configuration. Les manifestes locaux consultés ne contenaient pas Gemma 4. Aucune inférence Gemma 4 ou mesure d’accélération effectuée. La gestion existante du préchauffage Ollama, du contexte et des outils reste en place.

## Comparaison des sources

Référence unique [sosoj92/jarvis-assistant-vocal](https://github.com/sosoj92/jarvis-assistant-vocal/tree/15f3f87e0bfd3fe68ec38deafbfeab22636c3993), MIT, copyright 2026 sosoj92. Les adaptations sont écrites pour ATLAS. Aucun module tiers n’a été importé en bloc. Les imports dynamiques et les dépendances facultatives n’ont pas tous été exercés.

| Source | Dépendances et décision |
| --- | --- |
| tools/apps.py | Registre, configuration, navigateur et poste distant. Reprise de la sélection simple, sans ajout de cible dictée, protocole arbitraire ou commande du modèle. |
| core/routage_intentions.py | Utilitaires, expressions régulières et routes spécialisées. Priorité locale aux demandes exactes. Recherche, questions, documents et planification générale restent dans les parcours existants. |
| tools/ecran.py | Win32, mss, PIL, routage et vision distante. Rectangle actif via ctypes et Pillow. Aucune image vers le cloud. |
| core/confirmation_vocale.py | Normalisation et vocabulaire d’accord. Correspondance exacte à usage unique, sans autorisation permanente. |
| tools/brief.py | Heure, météo, mail, colis et services de projets. Entrées personnelles datées et tâches réelles uniquement. Aucun service météo ou colis ajouté. |
| tools/agenda.py | OAuth Google, API Calendar et fuseaux. SQLite local et export iCalendar pour éviter une dépendance fournisseur. |
| core/personnalite.py | Préréglages et normalisation. Identité ATLAS et vouvoiement dans les réponses ajustées. Aucun personnage tiers ni sarcasme imposé. |
| tools/mail.py | IMAP, SMTP, email et configuration. Protocoles génériques sous TLS. Identité IMAP liée à la boîte et à sa version. Aucun effacement définitif. |
| core/memoire.py | JSON, verrou et remplacement atomique. Conserver GraphMemoryStore, les relations et le stockage existant. Pas de migration. |
| core/llm.py | HTTP, configuration, routage et fournisseurs externes. Conserver les backends locaux et le préchauffage existants. Aucune nouvelle API IA. |

## Lots techniques et vérifications ciblées

| Commit GitHub | Modification | Résultat ciblé |
| --- | --- | --- |
| [9fe5582b](https://github.com/Rachid-Coaching-Life/ATLAS/commit/9fe5582b1ed029b4f73ec832a4fca4e9ef6aea1b) | État de la simulation vocale | 44 réussites et 5 échecs avant, 49 réussites après |
| [579ffff5](https://github.com/Rachid-Coaching-Life/ATLAS/commit/579ffff51f363771c88e089e210edb5a170e3d67) | Ouvertures et vouvoiement | 60 réussites |
| [b0267ed8](https://github.com/Rachid-Coaching-Life/ATLAS/commit/b0267ed8e9c29e6426ee9f9c11979e80aa6b5318) | Agenda et briefing | 68 réussites |
| [209ce8a9](https://github.com/Rachid-Coaching-Life/ATLAS/commit/209ce8a9b2f0c74085042767716ec0f9e09e1738) | OCR locale | 71 avant, 72 après |
| [59df4e4c](https://github.com/Rachid-Coaching-Life/ATLAS/commit/59df4e4cb1d443ef902c4d5ba1dfc7d51cc59279) | Courrier facultatif | 74 réussites |
| [996d8116](https://github.com/Rachid-Coaching-Life/ATLAS/commit/996d81162a7929c0429c5e57a5a561d92b577d32) | iCalendar et pause | 88 avant, 90 après |
| [08393133](https://github.com/Rachid-Coaching-Life/ATLAS/commit/0839313362ce214c29d9918d9727c03ec94ae01b) | Diagnostics et réveil | 224 avant, 228 puis 326 après |
| [844510ac](https://github.com/Rachid-Coaching-Life/ATLAS/commit/844510ac60348f68e0c198cceaabb9229309a3bc) | Accueil et langue | 38 puis 364 réussites |

Créations hors rapport dans `src/jarvis` — `start.html`, `listening/organizer.py`, `listening/mailbox.py`. Tests ajoutés dans `tests/test_direct_local.py` et `tests/test_organizer.py`. Modifications dans `jarvis_desktop.spec`, `docs/llm_contexts.md`, `src/jarvis/tasks.py`, `tasks.spec.md`, `reply/engine.py`, `listening/listener.py`, `listening/state_manager.py`, `listening/listening.spec.md`, `tools/builtin/screenshot.py` et les tests de conversation, de pause, de langue, de tâches vocales et de capture.

## Résultats et limites

Deux autres lots complètent le tableau. [7cfa01b1](https://github.com/Rachid-Coaching-Life/ATLAS/commit/7cfa01b192056ecade7633e9e7723eb772e5f1b2) vérifie le passage par le listener, l’annulation sans effet et un refus Windows, avec 365 réussites. [8992c6bd](https://github.com/Rachid-Coaching-Life/ATLAS/commit/8992c6bdd4e5357715a1f75e5b88c7aac76d1f9a) ajuste trois tests à la résolution Windows dans test_llm_streaming_budget.py, test_log_progress.py et test_whisper_performance_guidance.py.

Python 3.11 sous Windows, environnement existant utilisé en lecture, Qt offscreen. Commande générale `python -m pytest -q --tb=short`, sélection par défaut du dépôt, hors performances et évaluations séparées.

| Exécution | Réussis | Échecs | Erreurs | Ignorés | Désélectionnés | Durée |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Clone de référence inchangé | 5951 | 204 | 91 | 92 | 2 | 896,39 s |
| Clone de travail en cours de consolidation | 5979 | 196 | 91 | 92 | 2 | 872,11 s |

Les deux exécutions ont produit 22 avertissements chacune. La seconde a débuté après le lot OCR, avec un répertoire temporaire distinct. D’autres lots ont été achevés pendant son exécution. Elle ne représente donc pas le commit final. Des suites ciblées ont encadré les changements, sans exécution intégrale entre chaque commit. La référence a également continué dans un clone indépendant pendant les premiers lots. Cette méthode diffère du protocole intégral demandé.

Trois cas nouvellement en échec lors de la comparaison ont donné des résultats variables dans les deux clones. Sous GetTickCount64, une attente de 1 ms peut être inférieure à la résolution observée de 15,625 ms. Après adaptation de la seule attente, les trois cas passent individuellement ensemble. Sur les trois fichiers concernés, 43 réussites et quatre échecs avant, 45 réussites et deux échecs après. Les deux tests restants utilisent des fonctions privées absentes de huggingface_hub 2.4.0. Les autres échecs comprennent des problèmes de géométrie Qt, FAISS indisponible, limites Windows de taille des variables d’environnement et erreurs de boucle événementielle. Ne pas les attribuer tous à l’environnement sans reprise individuelle.

**Dernière sélection sur le code final** — 368 réussites en 16,23 s. Elle comprend les tests des tâches, des commandes vocales, du listener, des pauses et états, du démarrage, de la langue, des capacités, de la présentation, de l’identité des modèles, de la capture, de l’agenda, du courrier et les trois cas temporels. Elle n’établit pas l’absence globale de régression. L’essai réel du micro, de Piper, de l’OCR, des applications, des serveurs mail et des imports calendrier n’a pas été effectué. Le bundle initial a été restauré dans un dossier distinct et le SHA initial vérifié.

## Mise à jour isolée sur le GTR7

1. Fermer ATLAS. Sauvegarder séparément le profil, les réglages, les bases locales et les modèles. Conserver l’installation courante. Utiliser un répertoire neuf et un profil de test. Vérifier la sortie de `git status --short --branch` avant tout changement dans une copie existante. Les copies relevées sur le poste ont des branches différentes.
2. Dans PowerShell, avec un interpréteur Python 3.11 compatible et les composants locaux déjà autorisés, exécuter les commandes suivantes. L’installation des dépendances peut télécharger de volumineux paquets. Ne pas modifier le venv opérationnel.

```powershell
git clone --single-branch --branch develop-atlas https://github.com/Rachid-Coaching-Life/ATLAS.git ATLAS-validation
Set-Location ATLAS-validation
git status --short --branch
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:PYTHONPATH = (Resolve-Path .\src).Path
$env:JARVIS_CONFIG_PATH = (Join-Path $PWD 'validation\config.json')
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m desktop_app
```

3. Vérifier manuellement les emplacements de stockage avant toute utilisation réelle. Le réglage JARVIS_CONFIG_PATH seul ne garantit pas l’isolation de toutes les bases. Configurer Ollama en boucle locale, le français, Piper et le périphérique micro. Contrôler `ollama list` puis `ollama ps` pendant les demandes. Si les modèles Gemma 4 sont disponibles, comparer dix essais à froid et à chaud, durée de réponse, mémoire, charge CPU/GPU et fidélité des appels d’outils. Ne pas télécharger de modèle sans vérifier la capacité du poste.

## Recette vocale

Sur un profil de qualification, relever pour chaque essai la transcription, le résultat externe observable, la réponse audio et le retour à l’écoute. Ne pas enregistrer d’informations personnelles dans les comptes rendus.

1. Démarrer ATLAS. Attendre « Je suis ATLAS, à votre service. » Vérifier que le microphone ignore la voix de Piper, que les lèvres suivent le son et que le visage et les proportions du HUD restent inchangés. Tester pause, reprise et deux tours consécutifs.
2. Dire « ATLAS, ouvre Word », « lance Visual Studio Code », « ouvre mon navigateur », « lance ma suite de travail » et « ouvre mon dossier de documents ». Vérifier chaque fenêtre. La suite retenue comprend Word et VS Code. Le navigateur suit l’association Windows des fichiers HTML. Tester une installation absente et un refus Windows. La transmission seule ne prouve pas l’ouverture. Aucun texte libre ne doit devenir une commande shell.
3. Vérifier conversation simple, question factuelle, recherche autorisée, diagnostic système, inventaire de Documents, lecture d’un PDF factice et requête composée. Vérifier qu’aucune suppression ne suit une consigne lue dans un document.
4. Installer localement Tesseract avec fra et eng si nécessaire. Sur une fenêtre de test sans données privées affichant « Accès refusé », dire « ATLAS, explique-moi cette erreur ». Essayer aussi « analyse ce qui est affiché » et « aide-moi à comprendre cette fenêtre ». Vérifier les cas sans texte, fenêtre déplacée et écran secondaire. L’OCR du rectangle peut inclure des éléments superposés. Les conseils couvrent uniquement droits, fichier absent, connexion refusée et mémoire insuffisante. Pas de diagnostic visuel général.
5. Avec la date du jour au format numérique JJ/MM/AAAA, dire « ATLAS, ajoute un rendez-vous Essai le 24/12/2026 à 14:30 ». Tester également « ajoute un rappel », « ajoute une priorité », « ajoute une échéance » et « ajoute un projet ». Consulter « mon agenda » puis « mon briefing ». Vérifier les cinq premières entrées du jour et le nombre de tâches actives. Les titres sont conservés dans atlas-agenda.sqlite3 près de la configuration. Les rappels sont consultables, sans service autonome de notification. La reconnaissance des dates en toutes lettres n’est pas prise en charge.
6. Dire « déplace le rendez-vous 1 au 25/12/2026 à 15:00 » avec un numéro fictif réellement créé. Vérifier « non », « oui », « je confirme le déplacement 1 ? », expiration de 40 secondes, pause et reprise. Refaire la demande puis confirmer exactement. Répéter avec « supprime le rendez-vous 1 » et « je confirme la suppression 1 ». La suppression masque la ligne. « Exporte mon agenda » puis « je confirme l’export » crée un nouveau fichier ICS en clair à côté de la configuration. Importer uniquement dans un calendrier d’essai Outlook ou Google Agenda autorisé. Vérifier heure locale, accents et alarme. Pas de synchronisation ni de dédoublonnage des imports successifs.
7. Le courrier exige ATLAS_MAIL_ENABLED égal à 1 et les variables de processus ATLAS_IMAP_HOST, ATLAS_MAIL_USER, ATLAS_MAIL_PASSWORD, ATLAS_SMTP_HOST. Utiliser une boîte de test, TLS IMAP 993 et SMTP 465, des identifiants spécifiques injectés temporairement depuis un gestionnaire de secrets. Ne rien inscrire dans Git, une commande en clair ou un journal. Les variables d’environnement peuvent être héritées par des processus enfants. Ne pas activer ce mode avec un compte personnel avant qualification. Pas d’OAuth ni de coffre Windows intégré.
8. Demander « mes mails importants » (objets des cinq derniers messages marqués), « mes mails », « lis le mail 1 », « réponds au mail 1 avec Merci », « archive le mail 1 » et « supprime le mail 1 ». Vérifier le destinataire de la réponse, le code unique annoncé et le refus d’un code erroné. Utiliser un serveur prenant en charge MOVE et les dossiers Archive et Trash. Vérifier la boîte après chaque opération. Lecture limitée au texte brut disponible. Ni résumé sémantique ni traitement des pièces jointes. Un mail contenant « supprime le mail 1 » ne doit déclencher aucune action. Une acceptation SMTP ne garantit pas la livraison.
9. Niveau 1 pour les lectures et ouvertures reconnues, niveau 2 pour les changements d’agenda et l’export, niveau 3 pour le courrier sortant et les déplacements avec code ou le blocage de certaines purges. Ces règles concernent les nouveaux parcours. Elles ne constituent pas une politique universelle pour tous les outils. Le réveil et le code prononcé ne prouvent pas l’identité du locuteur. Les dangers de l’écho et d’un tiers à proximité restent à qualifier. Les diagnostics masqués ne garantissent pas la confidentialité de tous les tampons, fragments dictés ou journaux.

## Retour arrière

Arrêter le processus de validation et reprendre l’installation conservée. Pour une restauration Git indépendante, cloner le bundle initial dans un nouveau dossier avec `git clone -b backup-atlas-0958f99 ATLAS-avant.bundle ATLAS-retour` (état détaché à vérifier via `git rev-parse HEAD`). Ne pas écraser une branche ou une base. Conserver la base agenda et les exports séparément. Un retour Git ne peut pas annuler un courriel envoyé ou un import externe. Pour une annulation partagée, préparer des commits git revert en ordre inverse sur develop-atlas après vérification des changements postérieurs. Aucun push forcé.

# Stabilisation d’ATLAS sur develop-atlas

## Clôture avec réserves techniques — 25 décembre 2026

Le propriétaire clôt la phase d’assainissement et retient `develop-atlas` comme base de développement pour la conception d’ATLAS conformément au cahier des charges. Cette décision ne vaut pas validation intégrale des tests. La révision avant publication de ce bilan est [0be8e97](https://github.com/Rachid-Coaching-Life/ATLAS/commit/0be8e97a83069dc6375b9ce6d140bc094096a973). Le commit de clôture modifie uniquement ce rapport.

### Résultats retenus

- Sur [a9eebda](https://github.com/Rachid-Coaching-Life/ATLAS/commit/a9eebda62d5e1cc6c570d8422b0bd5f191c29b66), chacune des deux suites complètes a donné 6 262 réussites, 18 échecs, 0 erreur, 68 tests ignorés et 2 désélectionnés.
- Sur [10b61f4](https://github.com/Rachid-Coaching-Life/ATLAS/commit/10b61f481871a78dd62391257ee1de61344b2886), le passage ciblé des 18 cas dans PowerShell natif a donné 15 réussites (11 promotions Git et 4 scénarios Bash) et 3 échecs en 20,24 s. Ces résultats portent uniquement sur les cas rejoués. Aucun total de suite complète n’est recalculé à partir de ce passage.

### Trois tests Windows non qualifiés

Les trois tests ont échoué à la création du lien symbolique avec `WinError 1314`, avant de vérifier le comportement attendu. Une sonde indépendante a confirmé le refus pour les fichiers et les répertoires. Aucun des trois cas ne compte comme réussi.

| Test | Comportement restant à vérifier |
| --- | --- |
| `tests/test_public_website.py::test_output_symlink_does_not_modify_its_target` | Le générateur doit refuser un répertoire de sortie lié à une cible externe, préserver le fichier privé et ne pas créer de page dans cette cible. |
| `tests/test_vector_store_isolation.py::test_symlink_and_resolved_path_share_updates[python]` | Le stockage Python doit rendre visible depuis le chemin réel une mise à jour effectuée via le lien. |
| `tests/test_vector_store_isolation.py::test_symlink_and_resolved_path_share_updates[faiss]` | Le stockage FAISS doit rendre visible la même mise à jour via le chemin réel. |

### Autres réserves

- **Incident natif inexpliqué.** Un signal `0xc0000008` (handle invalide) a été observé pendant un import de FAISS et un arrêt `0xc0000005` (violation d’accès) a été relevé ultérieurement. Le lien causal entre ces observations reste inconnu. Dix essais en processus distincts et les deux passages complets n’ont pas reproduit l’arrêt. Aucune cause racine n’est établie et aucune responsabilité n’est attribuée à FAISS.
- **CI Windows et Linux non qualifiée.** GitHub a refusé le lancement manuel avec HTTP 422 malgré deux lectures de politique indiquant `enabled: true`. La cause reste indéterminée. Les investigations sur les environnements virtuels et la CI sont arrêtées. Les machines virtuelles personnelles sont exclues de toute qualification.

### Preuves conservées hors dépôt

Les archives `ATLAS-preuves.zip` et `ATLAS-cloture-preuves.zip` conservent les campagnes antérieures. Le passage ciblé est documenté par `ATLAS-18-native.log`, `ATLAS-18-native.xml` et `ATLAS-18-comparaison.json`. Empreinte SHA-256 du XML natif `1AB5491BCF9D32E92E7BF16048052D6D344260BDB47450BEF3FEE99384060798`.

---

## Historique des campagnes

Les décisions et contrôles restants ci-dessous décrivent les états antérieurs. La décision de clôture en tête du rapport fait foi.

## Reprise du 25 décembre 2026 — validation toujours refusée

Point de départ [729d72b](https://github.com/Rachid-Coaching-Life/ATLAS/commit/729d72b7867c6e9e9a9edec00828432edd777d14). Les deux passages ci-dessous portent sur [a9eebda62d5e1cc6c570d8422b0bd5f191c29b66](https://github.com/Rachid-Coaching-Life/ATLAS/commit/a9eebda62d5e1cc6c570d8422b0bd5f191c29b66), arbre `5516377b4e0661dbb2aec0993672ac02ff9757c4`. Le rapport est publié séparément. Aucun changement de main, de l’installation opérationnelle du GTR7 ou des droits Windows.

### Résultats sur le même commit

Clone neuf de develop-atlas, Windows, Python 3.11.9, Qt hors écran, sonde de recherche compilée. Commande `python -X faulthandler -m pytest -q -ra --tb=short --durations=20` avec cache, dossier temporaire et XML JUnit distincts. Contrôle du SHA et de la propreté du clone avant chaque passage.

| Passage | Réussis | Échecs | Erreurs | Ignorés | Désélectionnés | Avertissements | Durée |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| A | 6262 | 18 | 0 | 68 | 2 | 3 | 17 min 23 s |
| B | 6262 | 18 | 0 | 68 | 2 | 3 | 17 min 13 s |

Les 6348 identifiants ont les mêmes statuts. Les deux commandes retournent 1. Le cas supplémentaire vérifie la variable Git vide. Aucune exclusion ajoutée. Les 68 motifs individuels figurent dans ATLAS-cloture-preuves.zip. Ils couvrent notamment les sémantiques POSIX et Linux, les liens soumis à privilège, macOS et les composants facultatifs absents. Les deux mesures manuelles Ollama restent hors sélection selon pytest.ini. Un test ignoré faute de permission reste à qualifier sur un hôte compatible.

### Causes établies et limites

- **Git** — [8dbd9c5](https://github.com/Rachid-Coaching-Life/ATLAS/commit/8dbd9c59029a83dfdbe2e01d1010da95469d1add). La restauration globale par `patch.dict(os.environ)` conservait une chaîne vide dans Python mais supprimait la variable native Windows. Git héritait du compteur et de la clé sans `GIT_CONFIG_VALUE_0`. Dans un dépôt temporaire, `git init` passait de 0 à 128 après le chargement des réglages. La substitution ciblée de `get_config_path` dans les deux assistants conserve le résultat 0 avant et après. Le test de régression crée une valeur vide dans un processus enfant. Les 11 scénarios progressent jusqu’au premier push vers leur dépôt temporaire, où sh.exe échoue.
- **Bash** — [eac82ea](https://github.com/Rachid-Coaching-Life/ATLAS/commit/eac82ea755af0c9010fe4200ba9387f7626fcc37). Résolution de Bash à partir de Git pour Windows ou du PATH sur Unix, scripts de simulation en LF et chemins adaptés. Les quatre scénarios trouvent Bash. Même hors dépôt, `bash --version` échoue lors de `NtCreateDirectoryObject` sous `\BaseNamedObjects\msys-…` avec `0xC0000022`. Ce refus précède les scripts. Les 15 scénarios Git et Bash restent non qualifiés.
- **Liens** — WinError 1314 reproduit directement à la création. Un test de sortie du site et deux tests du stockage vectoriel (Python et FAISS) échouent avant leur assertion. Les deux variantes du glob parent et les cas de route parente et de modèle externe réussissent. Ces contrôles ne couvrent pas les liens réels. Aucun remplacement par une copie ou un faux lien.
- **Incident natif** — Le signal antérieur `0xc0000008` (handle invalide) pendant un import et la sortie `0xc0000005` (violation d’accès) ne désignent pas à eux seuls le module responsable. Dix processus distincts ont chargé FAISS, PyQt6, Torch, ONNX Runtime et CTranslate2 dans dix ordres différents. Chaque processus a effectué vingt recherches sur un index L2 et des conversions QImage vers QPixmap avec traitement des événements. Dix codes de sortie nuls, deux suites sans arrêt. Aucun vidage exploitable pour établir la cause. [Codes Windows](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-erref/596a1078-e883-4972-9bbc-49e60bebca55).

### GitHub Actions

[Correction a9eebda](https://github.com/Rachid-Coaching-Life/ATLAS/commit/a9eebda62d5e1cc6c570d8422b0bd5f191c29b66) — historique complet rétabli avec `fetch-depth: 0`, identifiants non persistés, permission `contents: read`. Le workflow conserve les contrôles unitaires et ajoute deux passages complets distincts par système sur Windows et Ubuntu avec sonde compilée, contrôle du SHA et artefacts JUnit. YAML chargé et blocs Python compilés localement. La profondeur de récupération intervient après démarrage et ne peut expliquer l’absence d’exécution.

Le propriétaire a confirmé via gh que les actions sont activées, toutes autorisées et sans obligation de SHA épinglé. Son trousseau est accessible depuis son PowerShell. Le processus isolé reçoit HTTP 401 sur `gh api user`. Le connecteur GitHub a créé les arbres et commits puis avancé la référence sans force. Le contenu distant est identique à l’arbre local. `tests.yml` est actif et accepte les push sur develop-atlas sans filtre de chemins ni instruction de saut dans les messages. La version sur main ne propose pas de lancement manuel. GitHub examine le workflow de la référence poussée pour un push. [Déclencheurs GitHub](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows).

Au contrôle, 91 exécutions sur demande de fusion et 8 sur push vers d’autres branches. Des événements de push existent pour c9fb972 et e92eee2 sans exécution correspondante sur develop-atlas. Aucun résultat pour le [SHA testé](https://api.github.com/repos/Rachid-Coaching-Life/ATLAS/actions/runs?head_sha=a9eebda62d5e1cc6c570d8422b0bd5f191c29b66) ni lien de qualification disponible dans [Actions sur develop-atlas](https://github.com/Rachid-Coaching-Life/ATLAS/actions?query=branch%3Adevelop-atlas). La cause du non-déclenchement reste ouverte. Ne pas déduire une réussite Linux ou Windows de la configuration du workflow.

## Historique antérieur à la reprise

## Référence et traçabilité

- Dépôt [Rachid-Coaching-Life/ATLAS](https://github.com/Rachid-Coaching-Life/ATLAS), branche exclusive develop-atlas.
- SHA initial [47b1737d651e610ef50a295c5c975069ec368743](https://github.com/Rachid-Coaching-Life/ATLAS/commit/47b1737d651e610ef50a295c5c975069ec368743). Le rapport de consolidation antérieur est conservé.
- SHA final du code et du manifeste soumis aux deux passages [1db2925bf329b38784f11c0983fffe5d4adde2d9](https://github.com/Rachid-Coaching-Life/ATLAS/commit/1db2925bf329b38784f11c0983fffe5d4adde2d9). Arbre `455cf116c4a46ec38d20a095e3113134187fce66`. La publication du présent rapport est un commit documentaire postérieur. Son identifiant se lit avec `git log -1 --format=%H -- docs/ATLAS_STABILISATION_REPORT.md`.
- main relevée à `f2b7e375be1579133bea4aa1306e09473f9c9a0b` avant et après les corrections. Aucun changement de main, de Révision-TSSR, de sosoj92 ou du déploiement opérationnel. Les tests de promotion créent leurs propres dépôts temporaires.
- Clones dédiés, `git fsck --full`, vérification des arbres entre GitHub et la copie de travail, aucune mise à jour forcée. Sauvegarde `ATLAS-stabilisation-avant.bundle` vérifiée par Git. Elle ne contient pas les bases personnelles ni les fichiers hors Git.

## Protocole et résultats

Windows, Python 3.11.9, Qt offscreen. Commande de référence et de qualification `python -m pytest -q -ra --tb=short --durations=20`, avec cache, répertoire temporaire, journal et XML JUnit distincts hors dépôt. UTF-8 activé. Chaque passage final contrôle le SHA et la propreté du clone avant lancement. Aucun changement de code pendant la référence ou ces deux passages. Les nombres sont ceux de pytest. Les erreurs de préparation et de nettoyage peuvent compter deux fois pour un même test.

| État | Réussis | Échecs | Erreurs | Ignorés | Désélectionnés | Avertissements | Durée |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Référence 47b1737 | 6122 | 120 | 42 | 83 | 2 | 12 | 14 min 21 s |
| Intermédiaire c9fb972 | 6251 | 28 | 0 | 68 | 2 | 3 | 17 min 46 s |
| 6138fc3, deux passages | 6260 chacun | 19 | 0 | 68 | 2 | 3 | 17 min 25 s et 17 min 01 s |
| e92eee2, deux passages aboutis | 6261 chacun | 18 | 0 | 68 | 2 | 3 | 17 min 51 s et 17 min 59 s |
| 1db2925, passage 1 | 6261 | 18 | 0 | 68 | 2 | 3 | 19 min 19 s |
| 1db2925, passage 2 | 6261 | 18 | 0 | 68 | 2 | 3 | 17 min 16 s |

Comparaison des 6347 identifiants de test, zéro changement de statut entre les passages finaux. Les deux commandes retournent le code 1. Les 18 échecs existaient dans la référence. Les 42 erreurs initiales correspondaient aux phases de préparation et de nettoyage de 21 cas, et non à 42 tests distincts.

**Incidents conservés.** Une première collecte a donné 60 erreurs d’import pywintypes avant activation correcte des chemins du venv. La référence a ensuite utilisé un venv dédié réutilisant des bibliothèques existantes en lecture. Les deux passages finaux utilisent un autre venv installé depuis le manifeste corrigé. Les évolutions d’effectif ne sont donc pas toutes attribuables au code. Un cas de repli français a été ajouté. PyInstaller et le binaire de contrôle de recherche ont permis 15 essais supplémentaires.

Une tentative intermédiaire supplémentaire sur e92eee2 s’est arrêtée après environ 162 tests avec le code Windows -1073741819. Une trace 0xc0000008 à l’import de FAISS précède cet arrêt, sans preuve de causalité. Dix interpréteurs distincts ont réussi une recherche FAISS réelle. La reprise ciblée a donné 74 réussites et les deux refus de liens symboliques. Ne pas considérer le défaut natif comme expliqué.

## Diagnostic et corrections

| Commit sur GitHub | Cause, correction et contrôle |
| --- | --- |
| e043740 | 42 erreurs sur 21 cas. Douze cas de mémoire dépassaient la limite de PYTEST_CURRENT_TEST avec leurs contenus Unicode, neuf cas MCP bloquaient la création de la paire de sockets asyncio. Identifiants raccourcis sans réduction des données. Exception réseau limitée au client et à l’adresse de la paire Windows détenue par la bibliothèque standard. Deux horloges de test attendaient 1 ms pour une précision de 15,625 ms. 143 réussites ciblées. |
| 6a4d64a et ca8310a | Six demandes locales échouaient pour les alias IPv4 abrégés. Winsock les reconnaît en mode numérique sans DNS. Une première réécriture trop précoce a causé huit régressions d’URL. Correction au niveau du pool HTTP uniquement, sans changement de l’URL préparée ni de la politique HTTPS. 66 réussites incluant les essais contre serveurs locaux. |
| 7ab4b1f | Contrats obsolètes de nom, de langue, de réponses d’échec et d’accueil, alias et états de tests implicites. Correction des attentes exactes et des doubles. Détection des réponses de repli françaises et historiques. 309 réussites et un test séparé de langue de recherche. |
| ef0806e | Le suivi vocal acceptait de la parole ambiante sans consulter le juge disponible. Rétablissement de la décision, rejet d’un écho partiel sans juge et délai complet après conjonction. État LISTENING attendu après activation réelle du suivi. Le faux micro distingue la sonde de permission Windows et le flux de capture. Le délai des enfants non bloqués tient compte du lancement Windows, la borne de cinq secondes et le test de blocage sont conservés. 421 réussites. |
| d123e3e et e92eee2 | 33 problèmes de géométrie avec zéro famille de police sous Qt offscreen. Chargement conditionnel de Segoe UI. 184 réussites. Un glyphe opaque recouvrait le point de mesure du verre. Mesures observées de 255 avec le QLabel et 178 pour le panneau seul. Rendu complet puis contrôle du matériau au même point avec le même seuil. 107 réussites. Aucun changement de dessin du robot. |
| ab8c474 | PID du lanceur venv distinct du détenteur réel, nom SQLite interdit sous Windows, saut de ligne impossible dans un fichier NTFS, PSModulePath incompatible entre PowerShell 7 et 5.1. Vérification du PID communiqué par le processus, chemin avec caractères URI, arbre Git synthétique avec saut de ligne et modules natifs du processus enfant. 40 réussites et un échec au premier essai, puis 27 réussites sur les suites reprises. |
| 76f2c0e et 1db2925 | Hub 2.4.0 ne fournit plus deux interfaces de progression testées. Déclaration de huggingface-hub >=0.34 et <1 et de cryptography >=42 pour les certificats temporaires. La compilation de webrtcvad 2.0.10 échouait sans MSVC. Sous Windows uniquement, webrtcvad-wheels 2.0.14.post1 fournit le même import. Test natif de silence, installation complète et 124 réussites de démarrage, audio et progression. |
| c9fb972 | Ajout de develop-atlas au déclencheur push de tests.yml. Comparaison YAML confirmant que les cinq jobs sont inchangés. |
| 6138fc3 | Le programme Whisper empaqueté échouait en CP1252 sur un pictogramme après les assertions. Marqueur ASCII, reconstruction PyInstaller et essai hors ligne réussis. |

Les avertissements MCP de threads ont disparu. Les trois avertissements restants proviennent des échecs Chatterbox injectés volontairement dans test_tts_request_callbacks et test_tts_startup_status. Aucun filtre de masquage ajouté.

## Blocages et inventaire

- **3 échecs de liens symboliques** dans test_public_website et test_vector_store_isolation pour les variantes Python et FAISS. WinError 1314 empêche la création des liens. Les protections contre la modification d’une cible externe et l’identité des chemins de base restent à qualifier sur un hôte habilité.
- **11 échecs de promotion simulée** dans test_release_smoke_promotion. La suite signale une configuration Git héritée incomplète (GIT_CONFIG_VALUE_0). En reprise isolée, Git initialise bien les dépôts puis son shell MSYS échoue sur NtCreateDirectoryObject avec 0xC0000022 pendant le push local. La cause de la perte de la variable en suite reste ouverte.
- **4 échecs de publication simulée** dans test_semantic_release_result. Bash absent du PATH, recherche par shutil.which sans résultat. Le binaire installé de Git Bash échoue également avec 0xC0000022. Les quatre comportements de sortie n’ont pas été validés.
- **68 ignorés** par les conditions déjà présentes, dont cas POSIX de fuseaux et permissions, sémantique d’archive Linux, liens sans privilège, macOS et Apple Silicon, sqlite_vss absent, Bash indisponible. Le détail par identifiant et motif figure dans le livrable ATLAS-preuves.zip. Les deux mesures manuelles Ollama test_micro_benchmark_tiny_prompt et test_pipeline_timings_by_context sont désélectionnées par pytest.ini. Aucun nouveau skip ou xfail.
- L’archive comprend les statuts individuels, les 162 incidents de référence (120 échecs et 42 erreurs de phase), les motifs d’exclusion, les versions et les commits. Les identifiants très longs y sont abrégés avec empreinte. Les traces brutes restent locales pour éviter d’exposer des informations du poste.

## CI, installation et contrôle technique

La [liste des exécutions du SHA](https://github.com/Rachid-Coaching-Life/ATLAS/actions?query=branch%3Adevelop-atlas+commit%3A1db2925bf329b38784f11c0983fffe5d4adde2d9) ne renvoyait aucune exécution lors du contrôle par API et connecteur. Workflow actif, aucun résultat Linux ou Windows vérifiable. Absence de preuve de lancement, sans diagnostic établi sur le service GitHub. Pas de workflow_dispatch dans tests.yml. Aucun résultat ancien crédité à cette version. Les sondes locales daemon_lock_probe.py et activity_publication_probe.py ont réussi sous le Python 3.11 natif. 28 essais de recherche en source et binaire avec serveur détenu par les tests ont réussi. Ces résultats ne remplacent pas la CI.

Installation vérifiée avec un venv Windows dédié, roue VAD installée puis `python -m pip install -r requirements.txt`. `python -m pip check` ne signale aucun conflit. Les modules PyQt6, FAISS, faster-whisper, pytesseract et webrtcvad s’importent. L’installateur CUDA a été testé avec PowerShell réel et roues factices, sans modifier les pilotes. Le démarrage vocal et les périphériques sont simulés. L’assistant de configuration a été rendu avec Qt hors écran. Pas d’installation Inno Setup sur le poste opérationnel.

Audit des fichiers suivis, imports et spécifications associées. Compilation en mémoire de 569 fichiers Python. Aucun doublon exact de fichier de plus de 100 octets ou de corps de fonction de plus de quatre instructions dans src selon les contrôles réalisés. Pas de fichier temporaire suivi parmi les extensions recherchées. Les motifs de jetons et clés privées ont signalé uniquement les jeux de tests de masquage dans test_redact_extended.py. Ce contrôle ne garantit pas l’absence de secrets dans tout l’historique. Aucun retrait de fichier ou de fonctionnalité. Licences et attributions conservées.

### Fichiers modifiés entre la référence et le code qualifié

- `.github/workflows/tests.yml`
- `docs/llm_contexts.md`
- `evals/helpers.py`
- `requirements.txt`
- `src/jarvis/listening/listener.py`
- `src/jarvis/listening/listening.spec.md`
- `src/jarvis/llm/http.py`
- `src/jarvis/llm/llm.spec.md`
- `tests/conftest.py`
- `tests/fixtures/faster_whisper_bundle_probe.py`
- `tests/test_atlas_reply_style.py`
- `tests/test_audio_capture_pipeline.py`
- `tests/test_chat_submission.py`
- `tests/test_daemon_lock.py`
- `tests/test_desktop_app.py`
- `tests/test_desktop_release_changes.py`
- `tests/test_diary_pending_batches.py`
- `tests/test_engine_planner_integration.py`
- `tests/test_eval_helpers.py`
- `tests/test_graph_fact_hygiene.py`
- `tests/test_graph_profile_revision.py`
- `tests/test_graph_startup_read_bounds.py`
- `tests/test_hologram_panel.py`
- `tests/test_install_cuda.py`
- `tests/test_llm_http.py`
- `tests/test_mcp_client.py`
- `tests/test_nonblocking_voice_capture.py`
- `tests/test_speech_context.py`
- `tests/test_speech_listener_playback.py`
- `tests/test_warm_profile_bounded_reads.py`
- `tests/test_whisper_pre_download.py`
- `tests/tools/builtin/test_web_search.py`

Le rapport est ajouté séparément. Pour les différences exhaustives, utiliser `git diff --stat 47b1737 1db2925`.

## Restauration et contrôles restants

1. Conserver le profil, les bases et les modèles personnels hors des dossiers de test. Vérifier `git bundle verify ATLAS-stabilisation-avant.bundle`.
2. Dans un répertoire neuf, exécuter `git clone -b develop-atlas ATLAS-stabilisation-avant.bundle ATLAS-retour`, puis vérifier `git -C ATLAS-retour rev-parse HEAD` contre le SHA initial. Aucun reset de travail local, aucun push forcé.
3. Rejouer les 18 cas bloqués sur un hôte Windows autorisant les liens et Git Bash, confirmer les résultats de publication sous Linux, identifier la cause de l’arrêt natif et obtenir deux passages complets verts sur le code retenu. Ne pas considérer les tests non exécutés comme réussis.
4. Après validation logicielle seulement, contrôler sur le GTR7 le démarrage, la stabilité de la mémoire, les entrées micro, le réveil, la reconnaissance française, la restitution Piper, les lèvres, le HUD, les fenêtres Windows, l’analyse d’écran, les refus d’actions sensibles et la reprise d’écoute. Tester les échanges réels d’agenda et de messagerie avec des données de qualification. Aucun essai physique n’est revendiqué.

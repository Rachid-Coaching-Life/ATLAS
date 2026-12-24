from types import SimpleNamespace
import pytest
from jarvis import tasks

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("phrase,name", [
    ("ouvre Word", "Word"), ("lance Visual Studio Code", "Visual Studio Code"),
    ("ouvre mon navigateur", "Navigateur"), ("lance ma suite de travail", "Suite"),
    ("ouvre mon dossier de documents", "Documents"),
])
def test_launch(monkeypatch, tmp_path, phrase, name):
    prompt = tasks._direct_voice_task_prompt("ATLAS, " + phrase + ".")
    assert tasks._desktop_target(prompt) == name
    monkeypatch.setenv("ProgramFiles", str(tmp_path))
    monkeypatch.setattr(tasks.Path, "home", lambda: tmp_path)
    (tmp_path / "Documents").mkdir()
    for path in ("Microsoft Office/root/Office16/WINWORD.EXE", "Microsoft VS Code/Code.exe"):
        file = tmp_path / path
        file.parent.mkdir(parents=True)
        file.touch()
    sent = []
    monkeypatch.setattr(tasks.os, "startfile", sent.append, raising=False)
    manager = tasks.TaskManager(object(), SimpleNamespace(), None)
    try:
        job = manager.wait_for_task(manager.submit(prompt))
        assert job.status == tasks.TaskStatus.COMPLETED
        assert "transmise" in job.result
        assert len(sent) == (2 if name == "Suite" else 1)
        assert all(tasks.Path(p).exists() for p in sent)
    finally:
        manager.shutdown()


@pytest.mark.parametrize("phrase", ["ouvre Word ?", "ouvre Word et supprime", "lance cmd",
                                    "ouvre Word.exe", "ne lance pas Word", "ouvre Word; calc"])
def test_no_arbitrary_launch(phrase):
    assert tasks._desktop_target(phrase) is None

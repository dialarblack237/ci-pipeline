import io
import json

from textstats.__main__ import main


def test_cli_reads_file(tmp_path, capsys):
    f = tmp_path / "a.txt"
    f.write_text("Hi there. Hi!", encoding="utf-8")
    assert main([str(f)]) == 0
    assert json.loads(capsys.readouterr().out)["words"] == 3


def test_cli_reads_stdin(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("a b c"))
    assert main([]) == 0
    assert json.loads(capsys.readouterr().out)["unique_words"] == 3


def test_cli_missing_file(capsys):
    assert main(["/no/such/file"]) == 1
    assert "error" in capsys.readouterr().err


def test_cli_too_many_args(capsys):
    assert main(["a", "b"]) == 2

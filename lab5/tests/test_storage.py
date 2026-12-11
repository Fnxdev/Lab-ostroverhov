from storage import load_text, save_report 
import pytest


@pytest.mark.parametrize("text", ["cat", "Привет", ""])
def test_load_text(tmp_path, text):
    path = tmp_path / "input.txt"
    path.write_text(text, encoding="UTF-8")
    assert load_text(path) == text


@pytest.mark.parametrize("text", ["cat", "Привет", ""])
def test_save_report(tmp_path, text):
    path = tmp_path / "repot.txt"
    save_report(path, text)
    assert path.read_text(encoding="UTF-8") == text


def test_load_text_missing_file(tmp_path):
    path = tmp_path / "missing.txt"
    with pytest.raises(FileNotFoundError):
        load_text(path)

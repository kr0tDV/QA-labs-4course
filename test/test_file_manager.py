import pytest
from file_manager import FileManager


def test_roundtrip(tmp_path):
    path = tmp_path / "data.csv"
    times = [0, 1, 2]
    values = [10.0, 11.5, 13.2]
    FileManager.save_csv(str(path), times, values)
    t2, v2 = FileManager.load_csv(str(path))
    assert t2 == times
    assert v2 == values


def test_mismatched_lengths(tmp_path):
    with pytest.raises(ValueError):
        FileManager.save_csv(str(tmp_path / "x.csv"), [0, 1], [10])


def test_bad_header(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("a,b\n1,2\n", encoding="utf-8")
    with pytest.raises(ValueError):
        FileManager.load_csv(str(path))
from pathlib import Path

import pytest

from csv2vcard.parse_csv import find_csv_files


def test_directory_discovery_matches_individual_file_rules(tmp_path: Path) -> None:
    inputs = [tmp_path / "a.CSV", tmp_path / "b.CsV", tmp_path / "c.csv"]
    for path in inputs:
        path.touch()
        assert find_csv_files(path) == [path]
    (tmp_path / "notes.txt").touch()
    (tmp_path / "nested.csv").mkdir()

    assert find_csv_files(tmp_path) == inputs


def test_directory_named_like_a_csv_is_not_input(tmp_path: Path) -> None:
    (tmp_path / "archive.csv").mkdir()
    with pytest.raises(ValueError, match="No CSV files"):
        find_csv_files(tmp_path)

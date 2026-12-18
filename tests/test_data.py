from pathlib import Path

import pytest

from clinrag.data import clean_text, load_notes


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        (
            "HISTORY:,  The patient, age 45, has pain.",
            "HISTORY: The patient, age 45, has pain.",
        ),
        (
            "HISTORY:  ,  The patient, age 45, has pain.",
            "HISTORY: The patient, age 45, has pain.",
        ),
        ("", ""),
        ("BP  140/90,  fell 2 times", "BP 140/90, fell 2 times"),
        ("chest\npain", "chest pain"),
        ("  ", ""),
        ("Allergies: penicillin, sulfa", "Allergies: penicillin, sulfa"),
        ("Patient has chest pain.", "Patient has chest pain."),
    ],
)
def test_clean_text(text: str, expected: str) -> None:
    assert clean_text(text) == expected


@pytest.fixture
def sample_csv(tmp_path: Path) -> Path:
    csv_path = tmp_path / "notes.csv"
    csv_path.write_text(
        "medical_specialty,transcription\n"
        " Cardiology,Patient has chest pain.\n"
        " Surgery,\n"
        " Radiology,   \n"
        " Neurology,Patient has headaches.\n"
    )
    return csv_path


def test_load_notes_drops_missing_text(sample_csv: Path) -> None:
    df = load_notes(sample_csv)
    assert len(df) == 2

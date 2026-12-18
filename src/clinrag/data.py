"""Load and clean MTSamples clinical notes."""

import re
from pathlib import Path

import pandas as pd


def clean_text(text: str) -> str:
    """fix "HISTORY:," quirks and collapse extra whitespace"""
    text = re.sub(r":\s*,", ":", text)
    return re.sub(r"\s+", " ", text).strip()


def load_notes(path: Path) -> pd.DataFrame:
    """Load MTSamples notes from a CSV and apply basic cleaning."""
    if not path.exists():
        raise FileNotFoundError(
            f"Can't find {path}. Download mtsamples.csv from Kaggle"
        )
    df = pd.read_csv(path)
    df["medical_specialty"] = df["medical_specialty"].str.strip()
    df = df.dropna(subset=["transcription"])
    has_text = df["transcription"].str.strip() != ""
    df = df[has_text]
    return df

"""Herbruikbare functies voor modeltraining en het opslaan van modellen."""

from pathlib import Path

import joblib
import pandas as pd


def split_features_target(
    df: pd.DataFrame,
    target: str
) -> tuple[pd.DataFrame, pd.Series]:
    return df.drop(columns=[target]), df[target]


def train_model(model, X: pd.DataFrame, y: pd.Series):
    model.fit(X, y)
    return model


def save_models(
    models: dict,
    model_dir: str | Path,
    suffix: str
) -> None:
    model_dir = Path(model_dir)
    model_dir.mkdir(parents=True, exist_ok=True)

    for name, model in models.items():
        joblib.dump(model, model_dir / f"{name}_{suffix}.pkl")

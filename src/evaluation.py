"""Herbruikbare functies voor het beoordelen en vergelijken van classifiers."""

import matplotlib.pyplot as plt
import pandas as pd
from IPython.core.display_functions import display

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)


def describe_models(models: dict) -> pd.DataFrame:
    return pd.DataFrame([
        {
            "Model": name,
            "Algorithm": type(model).__name__,
            "Features": model.n_features_in_,
            "Classes": model.n_classes_
        }
        for name, model in models.items()
    ])


def predict_models(models: dict, X: pd.DataFrame) -> dict:
    return {
        name: model.predict(X)
        for name, model in models.items()
    }


def compare_predictions(y_actual: pd.Series, predictions: dict) -> pd.DataFrame:
    return pd.DataFrame({
        "Actual": y_actual.to_numpy(),
        **predictions
    })


def classification_outcomes(
    y_actual: pd.Series,
    predictions: dict
) -> pd.DataFrame:

    results = []

    for name, y_pred in predictions.items():
        tn, fp, fn, tp = confusion_matrix(
            y_actual, y_pred, labels=[0, 1]
        ).ravel()

        results.append({
            "Model": name,
            "True Negative": tn,
            "False Positive": fp,
            "False Negative": fn,
            "True Positive": tp
        })

    return pd.DataFrame(results)


def classification_metrics(
    y_actual: pd.Series,
    predictions: dict
) -> pd.DataFrame:

    results = []

    for name, y_pred in predictions.items():
        results.append({
            "Model": name,
            "Accuracy": accuracy_score(y_actual, y_pred),
            "Precision": precision_score(y_actual, y_pred, zero_division=0),
            "Recall": recall_score(y_actual, y_pred, zero_division=0),
            "F1-score": f1_score(y_actual, y_pred, zero_division=0)
        })

    return pd.DataFrame(results)


def print_metrics_legend() -> None:
    print("Accuracy : Aandeel correcte voorspellingen")
    print("Precision: Aandeel positieve voorspellingen dat correct is")
    print("Recall   : Aandeel werkelijke positieven dat correct is herkend")
    print("F1-score : Harmonisch gemiddelde van precision en recall")
    print("\nScore range: 0–1")
    print("0 = slechtste score")
    print("1 = beste score")


def _model_plot_grid(num_models: int, figsize: tuple):
    # Ook bruikbaar wanneer een experiment minder of meer dan vier modellen heeft.
    if num_models < 1:
        raise ValueError("Er moet minimaal één model zijn.")

    ncols = min(num_models, 2)
    nrows = (num_models + ncols - 1) // ncols
    fig, axes = plt.subplots(nrows, ncols, figsize=figsize, squeeze=False)

    for ax in axes.flat[num_models:]:
        ax.set_visible(False)

    return fig, axes


from matplotlib.colors import ListedColormap

def plot_confusion_matrices(
    y_actual: pd.Series,
    predictions: dict,
    class_labels: tuple[str, str] = (
        "Edible", "Poisonous / not recommended"
    )
) -> None:

    fig, axes = _model_plot_grid(len(predictions), (13, 10))

    cmap = ListedColormap(["#D1FAE5", "#FEF3C7", "#FEE2E2"])

    cell_colors = [
        [0, 1],
        [2, 0]
    ]

    cell_labels = [
        ["Correct (TN)", "Incorrect (FP)"],
        ["Incorrect (FN)", "Correct (TP)"]
    ]

    text_colors = [
        ["#166534", "#92400E"],
        ["#991B1B", "#166534"]
    ]

    for ax, (name, y_pred) in zip(axes.flat, predictions.items()):

        matrix = confusion_matrix(y_actual, y_pred, labels=[0, 1])

        ax.imshow(cell_colors, cmap=cmap, vmin=0, vmax=2)

        for i in range(2):
            for j in range(2):

                ax.text(
                    j, i - 0.06,
                    str(matrix[i, j]),
                    ha="center",
                    va="center",
                    fontsize=24,
                    fontweight="bold",
                    color=text_colors[i][j]
                )

                ax.text(
                    j, i + 0.15,
                    cell_labels[i][j],
                    ha="center",
                    va="center",
                    fontsize=11,
                    color=text_colors[i][j]
                )

        ax.set_xticks([0, 1])
        ax.set_yticks([0, 1])

        ax.set_xticklabels([
            f"Predicted\n{label}" for label in class_labels
        ])

        ax.set_yticklabels([
            f"Actual\n{label}" for label in class_labels
        ])

        ax.set_title(name, fontsize=14, pad=15)
        ax.tick_params(length=0)

        for spine in ax.spines.values():
            spine.set_visible(False)

    plt.tight_layout()
    plt.show()
    plt.close(fig)


def plot_model_comparison(results_df: pd.DataFrame) -> None:

    ax = results_df.set_index("Model").plot(
        kind="bar",
        figsize=(12, 5),
        ylim=(0, 1),
        rot=0,
        edgecolor="black"
    )

    ax.set_title("Model performance comparison")
    ax.set_ylabel("Score (0–1)")
    ax.set_xlabel("Model")
    ax.legend(loc="lower right")

    plt.tight_layout()
    plt.show()
    plt.close(ax.figure)


def feature_importance(
    models: dict,
    feature_names: pd.Index
) -> pd.DataFrame:

    scores = {}

    for name, model in models.items():
        # Voorkom dat scores aan de verkeerde kolomnamen gekoppeld worden.
        if hasattr(model, "feature_names_in_") and not pd.Index(
            model.feature_names_in_
        ).equals(pd.Index(feature_names)):
            raise ValueError(f"Featurevolgorde komt niet overeen voor {name}.")

        scores[name] = model.feature_importances_ * 100

    importance_df = pd.DataFrame(scores, index=feature_names)
    importance_df.index.name = "Feature"

    return importance_df


def plot_feature_importance(
    importance_df: pd.DataFrame,
    top_n: int = 10
) -> None:

    fig, axes = _model_plot_grid(len(importance_df.columns), (16, 10))

    for ax, (name, importance) in zip(axes.flat, importance_df.items()):
        importance.nlargest(top_n).sort_values().plot(
            kind="barh",
            ax=ax,
            xlim=(0, 100)
        )

        ax.bar_label(ax.containers[0], fmt="%.1f%%", padding=3)
        ax.set_title(name)
        ax.set_xlabel("Feature importance (%)")

    fig.suptitle(f"Feature importance – Top {top_n} per model")
    fig.text(
        0.5, 0.01,
        f"All features combined = 100% per model with splits (only the top {top_n} are shown).",
        ha="center"
    )

    plt.tight_layout(rect=(0, 0.04, 1, 0.95))
    plt.show()
    plt.close(fig)


def group_feature_importance(
    importance_df: pd.DataFrame,
    model_names: list[str] | None = None
) -> pd.DataFrame:

    # Selecteer de modellen die moeten meetellen in het gemiddelde.
    if model_names is not None:
        importance_df = importance_df[model_names]

    # Tel de scores van bij elkaar horende binaire features op.
    grouped_importance = importance_df.groupby(
        importance_df.index.str.split("_").str[0]
    ).sum()

    grouped_importance["Average"] = grouped_importance.mean(axis=1)
    grouped_importance = grouped_importance.sort_values("Average")
    grouped_importance.index.name = "Feature group"

    return grouped_importance

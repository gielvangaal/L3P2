import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sdv.metadata import Metadata
from sdv.single_table import GaussianCopulaSynthesizer


def create_metadata(df: pd.DataFrame) -> Metadata:

    # metadata extraheren, geen keys infereren
    metadata = Metadata.detect_from_dataframes(
        data={"mushrooms": df},
        infer_keys=None
    )

    # statistisch datatype per kolom bepalen
    for col in df.columns:
        if col.endswith("_avg"):
            sdtype = "numerical"
        else:
            sdtype = "categorical"

        # statistisch datatype vastleggen in metadata
        metadata.update_column(
            table_name="mushrooms",
            column_name=col,
            sdtype=sdtype
        )

    return metadata


def generate_synthetic_data(
    df: pd.DataFrame,
    metadata: Metadata,
    num_rows: int
) -> pd.DataFrame:

    # synthesizer aanmaken en trainen
    synthesizer = GaussianCopulaSynthesizer(metadata)
    synthesizer.fit(df)

    # synthetische records genereren
    synthetic_data = synthesizer.sample(num_rows=num_rows)

    return synthetic_data


def plot_synthetic_comparison(
    real_df: pd.DataFrame,
    synthetic_df: pd.DataFrame,
    columns: list[str]
) -> None:

    units = {
        "cap-diameter_avg": "cm",
        "stem-height_avg": "cm",
        "stem-width_avg": "mm"
    }

    for col in columns:

        plt.figure(figsize=(10, 5))

        if col in units:

            sns.kdeplot(real_df[col], label="Real", fill=True)
            sns.kdeplot(synthetic_df[col], label="Synthetic", fill=True)

            plt.xlabel(f"{col} ({units[col]})")
            plt.ylabel(f"Probability density (1/{units[col]})")
            plt.legend()

        else:

            comparison = pd.DataFrame({
                "Real": real_df[col].value_counts(normalize=True),
                "Synthetic": synthetic_df[col].value_counts(normalize=True)
            }).fillna(0)

            comparison.plot(kind="bar", ax=plt.gca())
            plt.xlabel(col)
            plt.ylabel("Relative frequency (0–1)")

        plt.title(f"Real vs. Synthetic Data: {col}")
        plt.tight_layout()
        plt.show()
        plt.close()

def plot_synthetic_comparison_grouped(
    real_df: pd.DataFrame,
    synthetic_df: pd.DataFrame,
    attribute: str
) -> None:

    columns = real_df.filter(like=f"{attribute}_").columns

    comparison = pd.DataFrame({
        "Real": real_df[columns].mean(),
        "Synthetic": synthetic_df[columns].mean()
    })

    comparison.index = comparison.index.str.replace(
        f"{attribute}_", "", regex=False
    )

    comparison.plot(kind="bar", figsize=(10, 5))

    plt.title(f"Real vs. Synthetic Data: {attribute}")
    plt.ylabel("Relative frequency (0–1)")
    plt.xlabel(attribute)
    plt.tight_layout()
    plt.show()
    plt.close()
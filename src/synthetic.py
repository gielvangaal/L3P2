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

    for col in columns:

        plt.figure(figsize=(10, 5))

        if col.endswith("_avg"):

            sns.kdeplot(real_df[col], label="Real", fill=True)
            sns.kdeplot(synthetic_df[col], label="Synthetic", fill=True)

            plt.xlabel(col)
            plt.ylabel("Density")
            plt.legend()

        else:

            comparison = pd.DataFrame({
                "Real": real_df[col].value_counts(normalize=True),
                "Synthetic": synthetic_df[col].value_counts(normalize=True)
            }).fillna(0)

            comparison.plot(kind="bar", ax=plt.gca())
            plt.ylabel("Relative frequency")

        plt.title(f"Real vs. Synthetic Data: {col}")
        plt.tight_layout()
        plt.show()
        plt.close()
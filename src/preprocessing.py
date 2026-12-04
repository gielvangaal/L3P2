"""Voorbereiding, feature selection en encoding (later implementeren).

De uiteindelijke scikit-learn Pipeline moet de geleerde transformaties
samen met de classifier opslaan; fit uitsluitend op trainingsdata.
"""

import pandas as pd

# 2.1.4 Decode dataset
def decode_data(df):
    # ** = dictionary unpacking, hiermee neem je alle key-value pairs uit een bestaande dict over in een nieuwe dict
    df = df.copy() # kopie maken i.p.v. werken op oorspronkelijke df
    df.columns = df.columns.str.lower() # kolommen converteren naar lowercase

    colors = {
        "n": "brown", "b": "buff", "g": "gray", "r": "green", "p": "pink", "u": "purple", "e": "red", "w": "white",
        "y": "yellow", "l": "blue", "o": "orange", "k": "black"
    }

    surfaces = {
        "i": "fibrous", "g": "grooves", "y": "scaly", "s": "smooth", "d": "dry", "h": "shiny", "l": "leathery",
        "k": "silky", "t": "sticky", "w": "wrinkled", "e": "fleshy"
    }

    mappings = {
        "class": {
            "e": "edible", "p": "poisonous_or_not_recommended"
        },
        "cap-shape": {
            "b": "bell", "c": "conical", "x": "convex", "f": "flat", "s": "sunken", "p": "spherical", "o": "other"
        },
        "cap-surface": surfaces,
        "cap-color": colors,
        "does-bruise-or-bleed": {
            "t": "true", "f": "false"
        },
        "gill-attachment": {
            "a": "adnate", "x": "adnexed", "d": "decurrent", "e": "free", "s": "sinuate", "p": "pores", "f": "none",
            "?": "unknown"
        },
        "gill-spacing": {
            "c": "close", "d": "distant", "f": "none"
        },
        "gill-color": {
            **colors, "f": "none"
        },
        "stem-root": {
            "b": "bulbous", "s": "swollen", "c": "club", "u": "cup", "e": "equal", "z": "rhizomorphs", "r": "rooted"
        },
        "stem-surface": {
            **surfaces, "f": "none"
        },
        "stem-color": {
            **colors, "f": "none"
        },
        "veil-type": {
            "p": "partial", "u": "universal"
        },
        "veil-color": {
            **colors, "f": "none"
        },
        "has-ring": {
            "t": "true", "f": "false"
        },
        "ring-type": {
            "c": "cobwebby", "e": "evanescent", "r": "flaring", "g": "grooved", "l": "large", "p": "pendant",
            "s": "sheathing", "z": "zone", "y": "scaly", "m": "movable", "f": "none", "?": "unknown"
        },
        "spore-print-color": colors,
        "habitat": {
            "g": "grasses", "l": "leaves", "m": "meadows", "p": "paths", "h": "heaths", "u": "urban", "w": "waste",
            "d": "woods"
        },
        "season": {
            "s": "spring", "u": "summer", "a": "autumn", "w": "winter"
        }
    }

    def decode_value(value, mapping):
        if pd.isna(value):
            return value

        if value.startswith("["):
            codes = value.strip("[]").split(",")
            return [
                mapping.get(code.strip(), code.strip())
                for code in codes
            ]

        return mapping.get(value, value)

    for column, mapping in mappings.items():
        df[column] = df[column].apply(
            lambda value: decode_value(value, mapping)
        )

    return df

# 2.1.5 Convert datatypes
def convert_datatypes(df):
    df = df.copy()

    string_columns = [
        "family", "name", "class"
    ]

    numeric_columns = [
        "cap-diameter", "stem-height", "stem-width"
    ]

    boolean_columns = [
        "does-bruise-or-bleed", "has-ring"
    ]

    for column in string_columns:
        df[column] = df[column].astype("string")

    for column in numeric_columns:
        df[column] = df[column].apply(
            lambda value: [
                float(v) for v in value.strip("[]").split(",")
            ] if pd.notna(value) else None
        )

    for column in boolean_columns:
        df[column] = df[column].apply(
            lambda value: {"true": True, "false": False}[value[0]]
            if isinstance(value, list) else pd.NA
        ).astype("boolean")

    return df

# 2.1.6 Encoding
def encode_data(df):
    df = df.copy()

    numeric_columns = [
        "cap-diameter", "stem-height", "stem-width"
    ]

    # Split numerical ranges
    for column in numeric_columns:
        df[f"{column}_min"] = df[column].apply(
            lambda x: min(x) if isinstance(x, list) and x else None
        )

        df[f"{column}_max"] = df[column].apply(
            lambda x: max(x) if isinstance(x, list) and x else None
        )

        df = df.drop(columns=column)

    # Multi-hot encoding
    for column in df.columns:
        if df[column].apply(lambda x: isinstance(x, list)).any():

            encoded = df[column].explode().str.get_dummies()
            encoded = encoded.groupby(level=0).max()
            encoded = encoded.add_prefix(f"{column}_")

            # Preserve missing values
            encoded = encoded.astype("Int64")
            encoded.loc[df[column].isna()] = pd.NA

            df = df.drop(columns=column).join(encoded)

    return df
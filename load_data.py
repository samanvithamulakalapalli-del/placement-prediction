import os
import pandas as pd


# =========================================================
# DATASET PATH
# =========================================================

DATA_PATH = r"S:\2-1\MLNG\placement_predict_50k Dataset.csv"


# =========================================================
# LOAD DATA
# =========================================================

def load_data(path: str = DATA_PATH) -> pd.DataFrame:

    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Dataset not found at:\n{path}"
        )

    try:
        df = pd.read_csv(path)
    except Exception as e:
        raise Exception(
            f"Unable to read dataset: {e}"
        )

    return df


# =========================================================
# DATASET SUMMARY
# =========================================================

def get_data_summary(path: str = DATA_PATH) -> dict:

    df = load_data(path)

    summary = {
        "n_rows": int(df.shape[0]),

        "n_cols": int(df.shape[1]),

        "columns": list(df.columns),

        "dtypes": {
            col: str(dtype)
            for col, dtype in df.dtypes.items()
        },

        "missing_counts": {
            col: int(df[col].isna().sum())
            for col in df.columns
        },

        "preview": df.head(10).to_dict(
            orient="records"
        )
    }

    return summary


# =========================================================
# DUPLICATE COUNT
# =========================================================

def get_duplicate_count(
    path: str = DATA_PATH
) -> int:

    df = load_data(path)

    return int(
        df.duplicated().sum()
    )


# =========================================================
# TEST
# =========================================================

if __name__ == "__main__":

    data = load_data()

    print("\nDataset Loaded Successfully!")

    print(
        f"Rows    : {data.shape[0]}"
    )

    print(
        f"Columns : {data.shape[1]}"
    )

    print(
        f"Duplicates : {get_duplicate_count()}"
    )
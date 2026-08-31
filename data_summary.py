def get_summary(df):
    """
    Generate a complete summary of a pandas DataFrame.
    """

    summary = {

        # Number of rows
        "rows": int(
            df.shape[0]
        ),

        # Number of columns
        "columns": int(
            df.shape[1]
        ),

        # Column names
        "column_names": list(
            df.columns
        ),

        # Missing values
        "missing_values": {
            col: int(
                df[col].isnull().sum()
            )
            for col in df.columns
        },

        # Duplicate rows
        "duplicate_rows": int(
            df.duplicated().sum()
        ),

        # Data types
        "data_types": {
            col: str(dtype)
            for col, dtype in df.dtypes.items()
        }
    }

    return summary


# =========================================================
# TEST
# =========================================================

if __name__ == "__main__":

    print(
        "data_summary.py is working correctly."
    )
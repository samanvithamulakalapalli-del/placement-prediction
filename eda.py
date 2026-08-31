import os

# IMPORTANT: Use this before importing pyplot
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


# =========================================================
# PLOT FOLDER
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

PLOT_FOLDER = os.path.join(
    BASE_DIR,
    "static",
    "plots"
)


# =========================================================
# CREATE PLOT FOLDER
# =========================================================

def create_plot_folder():
    os.makedirs(
        PLOT_FOLDER,
        exist_ok=True
    )


# =========================================================
# GET NUMERIC COLUMNS
# =========================================================

def get_numeric_columns(df):

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    return numeric_columns


# =========================================================
# HISTOGRAM
# =========================================================

def create_histogram(df, column):

    create_plot_folder()

    print("Creating histogram...")

    if column not in df.columns:
        raise ValueError(
            f"Column '{column}' does not exist."
        )

    data = pd.to_numeric(
        df[column],
        errors="coerce"
    ).dropna()

    if len(data) == 0:
        raise ValueError(
            f"No numeric data available for '{column}'."
        )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    ax.hist(
        data,
        bins=20
    )

    ax.set_title(
        f"Histogram of {column}"
    )

    ax.set_xlabel(column)

    ax.set_ylabel("Frequency")

    fig.tight_layout()

    path = os.path.join(
        PLOT_FOLDER,
        "histogram.png"
    )

    fig.savefig(
        path,
        dpi=100,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(
        f"Histogram saved: {path}"
    )

    return path


# =========================================================
# SCATTER PLOT
# =========================================================

def create_scatter(
    df,
    x_column,
    y_column
):

    create_plot_folder()

    print("Creating scatter plot...")

    x = pd.to_numeric(
        df[x_column],
        errors="coerce"
    )

    y = pd.to_numeric(
        df[y_column],
        errors="coerce"
    )

    valid_data = pd.DataFrame({
        "x": x,
        "y": y
    }).dropna()

    if valid_data.empty:
        raise ValueError(
            "No valid numeric data available "
            "for scatter plot."
        )

    # Limit points for very large datasets
    # This keeps the chart fast.
    if len(valid_data) > 10000:
        valid_data = valid_data.sample(
            10000,
            random_state=42
        )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    ax.scatter(
        valid_data["x"],
        valid_data["y"],
        alpha=0.5,
        s=15
    )

    ax.set_title(
        f"{x_column} vs {y_column}"
    )

    ax.set_xlabel(x_column)

    ax.set_ylabel(y_column)

    fig.tight_layout()

    path = os.path.join(
        PLOT_FOLDER,
        "scatter.png"
    )

    fig.savefig(
        path,
        dpi=100,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(
        f"Scatter plot saved: {path}"
    )

    return path


# =========================================================
# BOXPLOT
# =========================================================

def create_boxplot(df, column):

    create_plot_folder()

    print("Creating boxplot...")

    data = pd.to_numeric(
        df[column],
        errors="coerce"
    ).dropna()

    if len(data) == 0:
        raise ValueError(
            f"No numeric data available "
            f"for boxplot: {column}"
        )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    ax.boxplot(
        data
    )

    ax.set_title(
        f"Boxplot of {column}"
    )

    ax.set_ylabel(column)

    fig.tight_layout()

    path = os.path.join(
        PLOT_FOLDER,
        "boxplot.png"
    )

    fig.savefig(
        path,
        dpi=100,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(
        f"Boxplot saved: {path}"
    )

    return path


# =========================================================
# CORRELATION MATRIX
# =========================================================

def create_correlation_matrix(df):

    create_plot_folder()

    print("Creating correlation matrix...")

    numeric_df = df.select_dtypes(
        include="number"
    )

    # Remove columns with no useful data
    numeric_df = numeric_df.dropna(
        axis=1,
        how="all"
    )

    if numeric_df.shape[1] < 2:
        raise ValueError(
            "At least two numeric columns "
            "are required for correlation matrix."
        )

    # Limit columns if dataset has many numeric columns
    # to prevent an extremely large chart.
    if numeric_df.shape[1] > 20:

        numeric_df = numeric_df.iloc[:, :20]

    correlation = numeric_df.corr()

    fig, ax = plt.subplots(
        figsize=(10, 8)
    )

    image = ax.imshow(
        correlation.values,
        interpolation="nearest",
        aspect="auto"
    )

    fig.colorbar(
        image,
        ax=ax
    )

    ax.set_xticks(
        range(
            len(correlation.columns)
        )
    )

    ax.set_yticks(
        range(
            len(correlation.columns)
        )
    )

    ax.set_xticklabels(
        correlation.columns,
        rotation=90,
        fontsize=8
    )

    ax.set_yticklabels(
        correlation.columns,
        fontsize=8
    )

    ax.set_title(
        "Correlation Matrix"
    )

    fig.tight_layout()

    path = os.path.join(
        PLOT_FOLDER,
        "correlation.png"
    )

    fig.savefig(
        path,
        dpi=100,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(
        f"Correlation matrix saved: {path}"
    )

    return path


# =========================================================
# CREATE ALL PLOTS
# =========================================================

def create_all_plots(df):

    print("\n==============================")
    print("Starting EDA")
    print("==============================")

    create_plot_folder()

    numeric_columns = get_numeric_columns(df)

    print(
        "Numeric columns:",
        numeric_columns
    )

    if len(numeric_columns) < 2:

        raise ValueError(
            "Your dataset has fewer than "
            "2 numeric columns."
        )

    # -----------------------------------------------------
    # HISTOGRAM
    # -----------------------------------------------------

    create_histogram(
        df,
        numeric_columns[0]
    )

    # -----------------------------------------------------
    # SCATTER
    # -----------------------------------------------------

    create_scatter(
        df,
        numeric_columns[0],
        numeric_columns[1]
    )

    # -----------------------------------------------------
    # BOXPLOT
    # -----------------------------------------------------

    create_boxplot(
        df,
        numeric_columns[0]
    )

    # -----------------------------------------------------
    # CORRELATION
    # -----------------------------------------------------

    create_correlation_matrix(
        df
    )

    print("\n==============================")
    print("All EDA charts created!")
    print("==============================\n")


# =========================================================
# TEST EDA.PY DIRECTLY
# =========================================================

if __name__ == "__main__":

    from load_data import load_data

    try:

        df = load_data()

        print(
            f"Dataset loaded: "
            f"{df.shape[0]} rows, "
            f"{df.shape[1]} columns"
        )

        create_all_plots(df)

    except Exception as e:

        print("\nEDA ERROR:")
        print(type(e).__name__)
        print(e)
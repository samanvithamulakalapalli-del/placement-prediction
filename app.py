from flask import (
    Flask,
    render_template
)

from load_data import (
    load_data,
    get_data_summary,
    get_duplicate_count
)

from data_summary import (
    get_summary
)

from eda import (
    create_all_plots
)


# =========================================================
# CREATE FLASK APP
# =========================================================

app = Flask(__name__)


# =========================================================
# HOME / DASHBOARD
# =========================================================

@app.route("/")
def index():

    return render_template(
        "index.html",
        active="none"
    )


# =========================================================
# DATA LOADING PAGE
# =========================================================

@app.route("/data-loading")
def data_loading():

    error = None

    summary = None

    duplicate_count = 0

    try:

        # Load dataset
        df = load_data()

        # Get summary
        summary = get_data_summary()

        # Get duplicate count
        duplicate_count = (
            get_duplicate_count()
        )

    except FileNotFoundError as e:

        error = str(e)

    except Exception as e:

        error = (
            f"Unexpected error: {e}"
        )

    return render_template(
        "data_loading.html",

        active="data-loading",

        summary=summary,

        duplicate_count=duplicate_count,

        error=error
    )


# =========================================================
# EDA PAGE
# =========================================================

@app.route("/eda")
def eda_page():

    error = None

    rows = 0

    columns = 0

    duplicates = 0

    try:

        # Load dataset
        df = load_data()

        # Dataset information
        rows = df.shape[0]

        columns = df.shape[1]

        duplicates = int(
            df.duplicated().sum()
        )

        # Create charts
        create_all_plots(df)

    except FileNotFoundError as e:

        error = str(e)

    except Exception as e:

        error = (
            f"Unable to create EDA charts: {e}"
        )

    return render_template(
        "eda.html",

        active="eda",

        rows=rows,

        columns=columns,

        duplicates=duplicates,

        error=error
    )


# =========================================================
# PREDICTION PAGE
# =========================================================

@app.route(
    "/prediction",
    methods=["GET", "POST"]
)
def prediction():

    prediction_result = None

    error = None

    if False:
        pass

    return render_template(
        "prediction.html",

        active="prediction",

        prediction=prediction_result,

        error=error
    )


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )
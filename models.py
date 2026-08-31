# models.py

from sklearn.model_selection import train_test_split

from sklearn.linear_model import (
    LinearRegression,
    LogisticRegression
)

from sklearn.metrics import (
    mean_absolute_error,
    r2_score,
    accuracy_score
)


# =========================================================
# LINEAR REGRESSION
# =========================================================

def linear_regression(df, features, target):

    # Input features
    X = df[features]

    # Target value
    y = df[target]

    # Split dataset into training and testing
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    # Create model
    model = LinearRegression()

    # Train model
    model.fit(
        X_train,
        y_train
    )

    # Make predictions
    predictions = model.predict(
        X_test
    )

    # Calculate Mean Absolute Error
    mae = mean_absolute_error(
        y_test,
        predictions
    )

    # Calculate R2 score
    r2 = r2_score(
        y_test,
        predictions
    )

    # Return results
    return {
        "model": model,
        "mae": float(mae),
        "r2": float(r2)
    }


# =========================================================
# LOGISTIC REGRESSION
# =========================================================

def logistic_regression(df, features, target):

    # Input features
    X = df[features]

    # Target value
    y = df[target]

    # Split dataset into training and testing
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    # Create model
    model = LogisticRegression(
        max_iter=1000
    )

    # Train model
    model.fit(
        X_train,
        y_train
    )

    # Make predictions
    predictions = model.predict(
        X_test
    )

    # Calculate accuracy
    accuracy = accuracy_score(
        y_test,
        predictions
    )

    # Return results
    return {
        "model": model,
        "accuracy": float(accuracy)
    }


# =========================================================
# TEST
# =========================================================

if __name__ == "__main__":

    print(
        "models.py loaded successfully."
    )
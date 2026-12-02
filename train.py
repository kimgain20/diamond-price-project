import argparse
from pathlib import Path

import pandas as pd
from joblib import dump
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import GridSearchCV, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


parser = argparse.ArgumentParser()
parser.add_argument("--finalize", action="store_true")
args = parser.parse_args()

csv_path = Path(__file__).with_name("diamonds.csv")
diamonds = pd.read_csv(csv_path)

X = diamonds[["carat", "cut", "color", "clarity"]]
y = diamonds["price"]

selected_columns = ["carat", "cut", "color", "clarity", "price"]
print(diamonds[selected_columns].isna().sum())

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
)

preprocessor = ColumnTransformer(
    transformers=[
        ("numeric", "passthrough", ["carat"]),
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            ["cut", "color", "clarity"],
        ),
    ]
)

if args.finalize:
    final_pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "model",
                RandomForestRegressor(
                    max_depth=20,
                    min_samples_leaf=5,
                    random_state=42,
                ),
            ),
        ]
    )

    final_pipeline.fit(X_train, y_train)
    y_pred = final_pipeline.predict(X_test)

    print("최종 랜덤포레스트 모델")
    print("max_depth: 20")
    print("min_samples_leaf: 5")
    print(f"최종 R²: {r2_score(y_test, y_pred):.4f}")
    print(f"최종 MAE: {mean_absolute_error(y_test, y_pred):.2f} 달러")

    model_path = Path(__file__).with_name("diamond_model.joblib")
    dump(final_pipeline, model_path)
    print(f"모델 저장: {model_path}")
else:
    linear_pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", LinearRegression()),
        ]
    )

    linear_r2_scores = cross_val_score(
        linear_pipeline,
        X_train,
        y_train,
        cv=5,
        scoring="r2",
    )
    linear_mae_scores = -cross_val_score(
        linear_pipeline,
        X_train,
        y_train,
        cv=5,
        scoring="neg_mean_absolute_error",
    )

    random_forest_pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "model",
                RandomForestRegressor(random_state=42),
            ),
        ]
    )

    param_grid = {
        "model__max_depth": [10, 20],
        "model__min_samples_leaf": [2, 5],
    }

    grid_search = GridSearchCV(
        random_forest_pipeline,
        param_grid=param_grid,
        cv=5,
        scoring="r2",
    )
    grid_search.fit(X_train, y_train)

    best_pipeline = grid_search.best_estimator_
    random_forest_r2_scores = cross_val_score(
        best_pipeline,
        X_train,
        y_train,
        cv=5,
        scoring="r2",
    )
    random_forest_mae_scores = -cross_val_score(
        best_pipeline,
        X_train,
        y_train,
        cv=5,
        scoring="neg_mean_absolute_error",
    )

    print("선형회귀")
    print(f"평균 R²: {linear_r2_scores.mean():.4f}")
    print(f"평균 MAE: {linear_mae_scores.mean():.2f} 달러")

    print("랜덤포레스트 최적 설정")
    print(f"max_depth: {grid_search.best_params_['model__max_depth']}")
    print(f"min_samples_leaf: {grid_search.best_params_['model__min_samples_leaf']}")
    print(f"평균 R²: {random_forest_r2_scores.mean():.4f}")
    print(f"평균 MAE: {random_forest_mae_scores.mean():.2f} 달러")

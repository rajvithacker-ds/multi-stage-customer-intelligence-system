"""Train every model and rebuild the files in models/.

Run from the project root: python train_pipeline.py
"""
import joblib

from src.customer_intelligence import build_intelligence_report
from src.data_preprocessing import preprocess_pipeline
from src.feature_engineering import create_engineered_features, select_features
from src.model_training import (
    cross_validate,
    get_best_model,
    save_model,
    save_training_results,
    split_data,
    train_all_models,
)
from src.utils import MODELS_DIR, TARGET_COL


def main():
    df, _, _ = preprocess_pipeline(save_artifacts=True)
    df = create_engineered_features(df)
    X, y = df.drop(columns=[TARGET_COL]), df[TARGET_COL]

    # The models are trained on the engineered features too, so the saved
    # column list has to include them.
    joblib.dump(list(X.columns), str(MODELS_DIR / "feature_columns.pkl"))

    importance, _ = select_features(X, y)
    importance.to_csv(MODELS_DIR / "feature_importance.csv", index=False)

    X_train, X_test, y_train, y_test = split_data(df)
    results = train_all_models(X_train, y_train, X_test, y_test)
    _, best = get_best_model(results)
    save_model(best["model"])
    save_training_results(results)
    joblib.dump(cross_validate(best["model"], X, y), str(MODELS_DIR / "cv_scores.pkl"))

    report = build_intelligence_report(df, best["model"], feature_cols=list(X.columns))
    report.to_csv(MODELS_DIR / "intelligence_report.csv", index=False)


if __name__ == "__main__":
    main()

import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer

class DataPipelineBuilder:
    @staticmethod
    def build(numerical_cols, categorical_cols):
        """
        Builds the standard data cleaning and feature engineering scikit-learn pipeline.
        """
        num_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ])

        cat_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore"))
        ])

        preprocessing = ColumnTransformer([
            ("num", num_pipeline, numerical_cols),
            ("cat", cat_pipeline, categorical_cols)
        ])

        return preprocessing

    @staticmethod
    def detect_drift(reference_data: pd.DataFrame, current_data: pd.DataFrame):
        """
        Mock drift detection. Emits DRIFT_DETECTED event if distribution moves.
        """
        # Typically evaluate KS-Statistic or Wasserstein distance here.
        return False

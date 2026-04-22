import mlflow
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV, train_test_split
from pipelines.data_pipeline import DataPipelineBuilder
import pandas as pd

class MLPipeline:
    def __init__(self, experiment_name: str = "agentic_automl"):
        self.experiment_name = experiment_name
        mlflow.set_experiment(experiment_name)

    def train_and_evaluate(self, df: pd.DataFrame, target_col: str, num_cols: list, cat_cols: list):
        """
        Executes hyperparameter tuning and model training with MLFlow experiment tracking.
        """
        X = df.drop(columns=[target_col])
        y = df[target_col]
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        preprocessor = DataPipelineBuilder.build(num_cols, cat_cols)
        X_train_processed = preprocessor.fit_transform(X_train)
        X_test_processed = preprocessor.transform(X_test)
        
        with mlflow.start_run():
            model = RandomForestClassifier(random_state=42)
            params = {
                "n_estimators": [100, 200],
                "max_depth": [5, 10]
            }
            
            grid = GridSearchCV(model, params, cv=3, scoring='f1')
            grid.fit(X_train_processed, y_train)
            
            best_model = grid.best_estimator_
            score = grid.score(X_test_processed, y_test)
            
            mlflow.log_params(grid.best_params_)
            mlflow.log_metric("f1_score", score)
            
            # Serialize
            joblib.dump(best_model, "best_model.pkl")
            joblib.dump(preprocessor, "preprocessor.pkl")
            
            return best_model, score

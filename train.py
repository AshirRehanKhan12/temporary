import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

train_df = pd.read_csv("cicd_build_training_dataset.csv")
features = [
    "changed_files",
    "build_duration",
    "previous_test_failures",
    "dependency_changes",
    "previous_build_errors",
]
X_train = train_df[features]
y_train = train_df["build_status"]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
joblib.dump(model, "model.pkl")
print("Model trained successfully and saved as model.pkl")

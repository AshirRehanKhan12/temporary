import os
import joblib
import pandas as pd

INPUT_PATH = "/input/data/cicd_build_test_data.csv"
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "predictions.csv")

def main():
    model = joblib.load("model.pkl")
    df = pd.read_csv(INPUT_PATH)
    features = [
        "changed_files",
        "build_duration",
        "previous_test_failures",
        "dependency_changes",
        "previous_build_errors",
    ]
    X_test = df[features]
    df["predicted_build_status"] = model.predict(X_test)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Inference complete. Predictions written to {OUTPUT_PATH}")

if __name__ == "__main__":
    main()

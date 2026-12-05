
from pathlib import Path
import sys

print("\n===== SakhiLens Health Check =====")
print("Python version:", sys.version.split()[0])

required_files = [
    "model_dashboard.py",
    "Steel_industry_data.csv",
    "sakhi_load_model.pkl",
    "train_model.py",
    "test_model.py",
    "evaluate_model.py",
    "explain_model.py",
    "run_sakhilens.bat"
]

print("\n1. Checking project files")

for filename in required_files:
    path = Path(filename)

    if path.is_file():
        print(f"[FOUND]   {filename}")
    else:
        print(f"[MISSING] {filename}")

print("\n2. Checking Python libraries")

libraries = [
    "streamlit",
    "pandas",
    "joblib",
    "sklearn",
    "plotly"
]

for library in libraries:
    try:
        __import__(library)
        print(f"[OK]      {library}")
    except ImportError:
        print(f"[MISSING] {library}")

print("\n3. Checking dataset")

try:
    import pandas as pd

    data_path = Path("Steel_industry_data.csv")

    if data_path.is_file():
        df = pd.read_csv(data_path)

        print("Dataset rows:", len(df))
        print("Dataset columns:", len(df.columns))

        required_columns = [
            "Usage_kWh",
            "WeekStatus",
            "Day_of_week",
            "Load_Type"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:
            print("Missing dataset columns:", missing_columns)
        else:
            print("[OK] Required dataset columns are present.")

except Exception as error:
    print("Dataset check failed:", error)

print("\n4. Checking trained model")

try:
    import joblib

    model_path = Path("sakhi_load_model.pkl")

    if model_path.is_file():
        model = joblib.load(model_path)
        print("[OK] Trained model loaded successfully.")
    else:
        print("[MISSING] Trained model file.")

except Exception as error:
    print("Model check failed:", error)

print("\n===== Health Check Finished =====")

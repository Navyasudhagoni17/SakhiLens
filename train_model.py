
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.metrics import ConfusionMatrixDisplay

import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("Steel_industry_data.csv")

print("Dataset loaded:", df.shape)

# 2. Select input features and target
features = [
    "Usage_kWh",
    "Lagging_Current_Reactive.Power_kVarh",
    "Leading_Current_Reactive_Power_kVarh",
    "CO2(tCO2)",
    "Lagging_Current_Power_Factor",
    "Leading_Current_Power_Factor",
    "NSM",
    "WeekStatus",
    "Day_of_week"
]

X = df[features]
y = df["Load_Type"]

# 3. Prepare categorical and numerical columns
categorical_features = ["WeekStatus", "Day_of_week"]

preprocessor = ColumnTransformer(
    transformers=[
        ("categories", OneHotEncoder(handle_unknown="ignore"),
         categorical_features)
    ],
    remainder="passthrough"
)

# 4. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# 5. Create and train the model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    ))
])

print("\nTraining model...")
model.fit(X_train, y_train)

# 6. Evaluate the model on test records
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nMODEL EVALUATION")
print("----------------")
print(f"Test accuracy: {accuracy * 100:.2f}%")

print("\nClassification report:")
print(classification_report(y_test, predictions))

# 7. Display a confusion matrix
ConfusionMatrixDisplay.from_predictions(
    y_test,
    predictions,
    xticks_rotation="vertical"
)
plt.title("SakhiLens - Load Type Classification")
plt.tight_layout()
plt.show()

# 8. Save the trained model
joblib.dump(model, "sakhi_load_model.pkl")

print("\nModel saved as sakhi_load_model.pkl")

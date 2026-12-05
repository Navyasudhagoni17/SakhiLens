
import joblib
import pandas as pd
import plotly.express as px

# Load the trained model
model = joblib.load("sakhi_load_model.pkl")

# Get the preprocessing and classifier steps
preprocessor = model.named_steps["preprocessor"]
classifier = model.named_steps["classifier"]

# Get feature names after preprocessing
feature_names = preprocessor.get_feature_names_out()

# Read the model's feature importance values
importance = classifier.feature_importances_

results = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importance
})

results = results.sort_values(
    "Importance", ascending=False
).head(10)

print("\nTOP 10 FEATURES USED BY THE MODEL")
print(results.to_string(index=False))

# Create a chart
fig = px.bar(
    results.sort_values("Importance"),
    x="Importance",
    y="Feature",
    orientation="h",
    title="SakhiLens: Top 10 Model Feature Importances",
    labels={
        "Importance": "Relative importance",
        "Feature": "Input feature"
    }
)

fig.show()

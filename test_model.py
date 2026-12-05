
import pandas as pd
import joblib

print("Loading trained model...")
model = joblib.load("sakhi_load_model.pkl")

print("Loading dataset...")
df = pd.read_csv("Steel_industry_data.csv")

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

sample = df[features].iloc[[0]]
actual = df["Load_Type"].iloc[0]
prediction = model.predict(sample)[0]

print("\nMODEL TEST")
print("Actual category:", actual)
print("Model output:", prediction)
print("\nTest completed successfully!")

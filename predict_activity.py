import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt
import os

# Load data
df = pd.read_csv("neo_data.csv")
df["date"] = pd.to_datetime(df["date"])

# Composite meteor activity index
df["activity_index"] = (
    1e6 / df["miss_distance"] + df["velocity"] / 10000 - df["magnitude"]
)

# Aggregate daily average
daily = df.groupby("date")["activity_index"].mean().reset_index()

# Prepare regression model
daily["days_since_start"] = (daily["date"] - daily["date"].min()).dt.days
X = daily[["days_since_start"]]
y = daily["activity_index"]

model = LinearRegression()
model.fit(X, y)

# Predict for next 2 days
future_days = np.array([[daily["days_since_start"].max() + i] for i in range(1, 3)])
future_preds = model.predict(future_days)

# Plot results
plt.figure(figsize=(10, 5))
plt.plot(daily["date"], y, marker='o', label="Observed Activity")
plt.plot(
    [daily["date"].max() + pd.Timedelta(days=i) for i in range(1, 3)],
    future_preds, 'r--', label="Predicted Activity"
)
plt.xlabel("Date")
plt.ylabel("Meteor Activity Index")
plt.title("Predicted Meteor Shower Intensity (Stellar Whisper)")
plt.legend()
plt.grid()
plt.tight_layout()

# Ensure static directory exists
os.makedirs("static", exist_ok=True)
plt.savefig("static/prediction_chart.png")
plt.close()

print("✅ Prediction chart saved to static/prediction_chart.png")

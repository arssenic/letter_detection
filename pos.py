import pandas as pd

# === CONFIGURATION ===
input_csv = "mouse_velocities.csv"
output_csv = "mouse_positions.csv"

# Load velocity data
df = pd.read_csv(input_csv, parse_dates=["timestamp"])

# Integrate velocities to get positions
df["pos_x"] = df["velocity_x"].cumsum()
df["pos_y"] = df["velocity_y"].cumsum()

# Save to new CSV
df[["timestamp", "pos_x", "pos_y"]].to_csv(output_csv, index=False)

print(f"Positions saved to {output_csv}")

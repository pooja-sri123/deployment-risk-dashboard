import pandas as pd
import numpy as np

np.random.seed(42)
n = 500

df = pd.DataFrame({
    "test_pass_rate": np.random.uniform(0.5, 1.0, n),
    "lines_changed": np.random.randint(1, 500, n),
    "files_changed": np.random.randint(1, 50, n),
    "hour_of_deploy": np.random.randint(0, 23, n),
    "days_since_last_deploy": np.random.randint(0, 30, n),
    "build_duration_sec": np.random.randint(30, 600, n),
})

# Simulate failures based on risk factors
df["failed"] = (
    (df["test_pass_rate"] < 0.75) |
    (df["lines_changed"] > 300) |
    (df["hour_of_deploy"] >= 20) |
    (df["days_since_last_deploy"] > 20)
).astype(int)

df.to_csv("data/builds.csv", index=False)
print(f"Generated {n} records. Failures: {df['failed'].sum()}")
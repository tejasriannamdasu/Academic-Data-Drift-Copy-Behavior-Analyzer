import random
import math
import copy
import numpy as np
import pandas as pd

roll = 24110011545
threshold = 5

data = []
for i in range(1, 11):
    data.append({
        "id": i,
        "marks": random.randint(40, 100),
        "attendance": random.randint(60, 100),
        "scores": [random.randint(10, 30), random.randint(10, 30)]
    })

shallow = copy.copy(data)
deep = copy.deepcopy(data)

mod = roll % 3

for i in range(len(data)):
    if (mod == 0) or (i % mod == 0):
        shallow[i]["marks"] += math.sqrt(shallow[i]["marks"])
        shallow[i]["scores"][0] += 2
        shallow[i]["attendance"] -= 5

        deep[i]["marks"] += math.sqrt(deep[i]["marks"])
        deep[i]["scores"][0] += 2
        deep[i]["attendance"] -= 5

df_o = pd.DataFrame(data)
df_s = pd.DataFrame(shallow)
df_d = pd.DataFrame(deep)

mean_o = np.mean(df_o["marks"])
mean_d = np.mean(df_d["marks"])
std = np.std(df_d["marks"])
drift = abs(mean_o - mean_d)

manual_mean = sum(df_d["marks"]) / len(df_d)

copy_fail = not df_o.equals(df_s)

result = "Copy Failure Detected" if copy_fail else (
    "Stable Data" if drift < 2 else
    "Minor Drift" if drift < threshold else
    "Critical Drift"
)

print("---- ACADEMIC DATA DRIFT AND COPY BEHAVIOR ANALYZER ----")
print(df_o, "\n")
print(df_s, "\n")
print(df_d, "\n")

print(f"Original Mean: {mean_o}")
print(f"Deep Copy Mean: {mean_d}")
print(f"Standard Deviation: {std}")
print(f"Drift: {drift}")

print("Tuple:", (mean_d, drift, std))
print(f"Manual Mean: {manual_mean}")
print(f"Result: {result}")
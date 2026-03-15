import pandas as pd
import numpy as np

np.random.seed(42)
sample = np.random.normal(0, 1, 1000)
df = pd.DataFrame(sample, columns=['value'])
df.to_csv('data/sample.csv', index=False)   # ✅ المسار ثابت لمجلد data
print("Sample CSV created at data/sample.csv")
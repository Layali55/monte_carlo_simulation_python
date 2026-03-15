import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/sample.csv')  

mean = df['value'].mean()
std = df['value'].std()
p5 = df['value'].quantile(0.05)
p95 = df['value'].quantile(0.95)

print(f"mean={mean}, std={std}, p5={p5}, p95={p95}")

plt.hist(df['value'], bins=30, color='skyblue', edgecolor='black')
plt.title("Monte Carlo Sample Distribution")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig('figures/distribution.png')  
plt.show()
print("Figure saved at figures/distribution.png")
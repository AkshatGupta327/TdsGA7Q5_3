import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ----------------------------
# Generate synthetic data
# ----------------------------
np.random.seed(42)  # reproducibility
segments = ["Budget", "Regular", "Premium", "VIP"]

# Simulated purchase amount distributions
data = {
    "Segment": np.repeat(segments, 150),
    "PurchaseAmount": np.concatenate([
        np.random.normal(50, 10, 150),    # Budget
        np.random.normal(120, 20, 150),   # Regular
        np.random.normal(250, 40, 150),   # Premium
        np.random.normal(500, 80, 150)    # VIP
    ])
}

df = pd.DataFrame(data)

# ----------------------------
# Seaborn styling
# ----------------------------
sns.set_style("whitegrid")
sns.set_context("talk")  # presentation-ready

# ----------------------------
# Create boxplot
# ----------------------------
plt.figure(figsize=(8, 8))  # for 512x512 pixels with dpi=64
ax = sns.boxplot(
    x="Segment", 
    y="PurchaseAmount", 
    data=df, 
    palette="Set2",
    width=0.6
)

# Add title and labels
ax.set_title("Purchase Amount Distribution by Customer Segment", fontsize=16, weight="bold")
ax.set_xlabel("Customer Segment", fontsize=14)
ax.set_ylabel("Purchase Amount (USD)", fontsize=14)

# ----------------------------
# Save figure
# ----------------------------
plt.savefig("chart.png", dpi=64, bbox_inches="tight")
plt.close()

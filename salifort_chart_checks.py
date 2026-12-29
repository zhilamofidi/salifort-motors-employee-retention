"""Supplemental charts using saved records and the notebook's confusion matrix."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
data = pd.read_csv(root / "data" / "HR_capstone_dataset.csv").drop_duplicates().copy()
data["salary_numeric"] = data["salary"].map({"low": 1, "medium": 2, "high": 3})
data = data.rename(columns={"time_spend_company": "tenure"})
cols = ["satisfaction_level", "last_evaluation", "number_project",
        "average_montly_hours", "tenure", "Work_accident", "left",
        "promotion_last_5years", "salary_numeric"]
labels = ["Satisfaction", "Evaluation", "Projects", "Monthly hours", "Tenure",
          "Work accident", "Left", "Promotion", "Salary category"]
corr = data[cols].corr()
fig, ax = plt.subplots(figsize=(9, 7.5))
im = ax.imshow(corr, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(len(cols)), labels, rotation=45, ha="right")
ax.set_yticks(range(len(cols)), labels)
for i in range(len(cols)):
    for j in range(len(cols)):
        v = corr.iloc[i,j]
        ax.text(j,i,f"{v:.2f}",ha="center",va="center",
                color="white" if abs(v)>.65 else "#172c27",fontsize=10)
fig.colorbar(im, ax=ax, fraction=.045, pad=.04)
ax.set_title("Correlation of numeric features · cleaned records")
fig.tight_layout()
fig.savefig(root / "salifort-correlation-annotated.png", dpi=160, bbox_inches="tight")
print(corr["left"].round(3))

# Original notebook cell 46, saved test confusion matrix; not refitted.
cm = np.array([[2169,152],[343,128]])
fig, ax = plt.subplots(figsize=(5.5,4.6))
im=ax.imshow(cm,cmap="Blues")
ax.set_xticks([0,1],["Stayed","Left"])
ax.set_yticks([0,1],["Stayed","Left"])
ax.set_xlabel("Predicted outcome")
ax.set_ylabel("Actual outcome")
for i in range(2):
    for j in range(2):
        ax.text(j,i,f"{cm[i,j]:,}",ha="center",va="center",
                color="white" if cm[i,j]>1000 else "#152f3f",fontsize=18)
ax.set_title("Logistic regression · saved test results")
fig.tight_layout()
fig.savefig(root / "salifort-confusion-matrix-annotated.png", dpi=160, bbox_inches="tight")

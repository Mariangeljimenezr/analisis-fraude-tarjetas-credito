# -*- coding: utf-8 -*-
"""
Created on Wed Mar 11 21:10:44 2026

@author: Mariangel Jiménez
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\Mariangel Jiménez\OneDrive\Escritorio\Data-analytics-portafolio\Análisis de fraude financiero\Data\creditcard.csv")

print(df.head())

sns.countplot(x="Class", data=df)

plt.title("Distribution of Fraud vs Normal Transactions")

plt.savefig("fraud_distribution.png", dpi=300)  

plt.show()

fraud = df[df["Class"] == 1]
normal = df[df["Class"] == 0]

print("Average fraud transaction:", fraud["Amount"].mean())
print("Average normal transaction:", normal["Amount"].mean())

plt.figure(figsize=(10,6))

sns.boxplot(x="Class", y="Amount", data=df)

plt.title("Transaction Amount Distribution")

plt.savefig("transaction_amount_analysis.png", dpi=300)

plt.show()

plt.figure(figsize=(12,10))

correlation = df.corr()

sns.heatmap(correlation, cmap="coolwarm", center=0)

plt.title("Feature Correlation Heatmap")

plt.savefig("correlation_heatmap.png", dpi=300)

plt.show()
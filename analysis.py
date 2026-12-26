# Foundations of programming for empirical science
# Week 9
# Assignment by Ido Ben Hamo

#### LOAD DATA AND DESCRIPTIVE STATISTICS ####

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("titanic.csv")
print(len(df))
print(df["Age"].mean())

#### AGE HISTOGRAM ####

df["Age"].plot.hist()
plt.title("Age of passengers")
plt.savefig("age_hist.png", dpi = 300)
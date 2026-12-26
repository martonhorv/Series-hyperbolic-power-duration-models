import os
import glob
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np



input_folder = r""  # path to folder containing all results files (including parameter estimates and fit metrics for each dataset)


files = sorted(glob.glob(os.path.join(input_folder, "*.xlsx")))

double = pd.read_excel(r"")   # path to double-hyperbolic model results

median_double = double["RMSE"].median()

triplehill = pd.read_excel(r"")     # path to triple-hyperbolic with Hill model results

median_triplehill = triplehill["RMSE"].median()


rmse_data = []


for file in files:

    df = pd.read_excel(file)

    rmse = df["RMSE"].to_numpy()

    rmse_data.append(rmse)


labels = [r"$CP+\frac{P_{an}}{1+t/\tau}$", 
              r"$CP+\frac{P_{an}}{1+(t/\tau)^n}$", 
              r"$\frac{P_1}{1+t/\tau_1}+\frac{P_2}{1+t/\tau_2}$", 
              r"$\frac{P_1}{1+(t/\tau_1)^{n_1}}+\frac{P_2}{1+(t/\tau_2)^{n_2}}$", 
              r"$\sum_{i=1}^3 \frac{P_i}{1+t/\tau_i}$", 
              r"$\sum_{i=1}^3 \frac{P_i}{1+(t/\tau_i)^{n_i}}$"
              ]



plt.rcParams.update({'font.size': 11})


fig, ax = plt.subplots(figsize=(12, 5))

sns.boxplot(rmse_data, notch=True, showfliers=False, boxprops={"facecolor": (.3, .5, .7, .5)}, medianprops={"color": "r", "linewidth": 2}, width=.5, showmeans=True, meanline=True, meanprops={"color": "green", "linewidth": 1.5}, ax=ax)

for i, rmse in enumerate(rmse_data, start=0):
    sns.swarmplot(x=np.full(len(rmse), i), y=rmse, ax=ax, size=2, color="black")

ax.set_ylabel("RMSE [W]")
ax.set_ylim(0, 50)
ax.set_xticklabels(labels, rotation=45, ha="right")

ax.hlines(median_double, -0.25, 5.25, linestyles=':', colors="gray")
ax.hlines(median_triplehill, -0.25, 5.25, linestyles=':', colors="gray")

plt.tight_layout()

plt.show()

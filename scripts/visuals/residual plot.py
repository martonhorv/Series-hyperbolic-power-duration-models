import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(r"")      # path to folder with result xlsx files

files = sorted(folder.glob("*.xlsx"))


plt.rcParams["font.size"] = 11



labels = [r"$CP+\frac{P_{an}}{1+t/\tau}$", 
              r"$CP+\frac{P_{an}}{1+(t/\tau)^n}$", 
              r"$\frac{P_{1}}{1+t/\tau_1}+\frac{P_2}{1+t/\tau_2}$", 
              r"$\frac{P_{1}}{1+(t/\tau_1)^{n_1}}+\frac{P_2}{1+(t/\tau_2)^{n_2}}$", 
              r"$\sum_{i=1}^3 \frac{P_i}{1+t/\tau_i}$", 
              r"$\sum_{i=1}^3 \frac{P_i}{1+(t/\tau_i)^n_i}$", 
              ]

fig, ax = plt.subplots(figsize=(10, 4))

i = 0

for file in files:
    df = pd.read_excel(file)
    x = range(len(df))
    mean, sd = df["mean"], df["sd"]
    time = df["time"]
    label = labels[i]
    i = i+1

    ax.plot(time, mean, label=label, linewidth=1.8)
    ax.fill_between(time, mean - sd, mean + sd, alpha=0.15)


ax.set_xlabel(r"$t$ [s]")
ax.hlines(0, 1, max(time), colors="dimgray", linestyles="--")
ax.set_ylabel(r"$P(t_i)-P_i$ [W]")
ax.legend(frameon=False, ncol=1, bbox_to_anchor=(1.0, .9))
ax.spines[["top", "right"]].set_visible(False)
ax.set_xscale('symlog', linthresh=1)

fig.tight_layout()

plt.show()

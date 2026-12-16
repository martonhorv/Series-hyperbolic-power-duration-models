import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


df = pd.read_excel(r"3_double all_.xlsx")


P_c = []

for row in df.itertuples(index=False):

    r = row.Pan / row.CP

    t_cross = (1 - r) / (r / row.tau2 - 1 / row.tau1)

    P_cross = row.Pan / (1+t_cross/row.tau1) + row.CP / (1+t_cross/row.tau2)

    P_c.append(P_cross)


P_c = np.asarray(P_c)


# Crossover power
width_Pc = 2 * (np.percentile(P_c, 75) - np.percentile(P_c, 25)) * len(P_c)**(-1/3)
n_c = (max(P_c) - min(P_c)) / width_Pc


sns.histplot(P_c[np.isfinite(P_c)], bins=np.round(int(n_c), decimals=0), label=r"$P_c$", alpha=0.6, stat="percent")

plt.vlines(np.median(P_c), 0, 16, linestyles="--", color="red", lw=1, label="median")
plt.vlines([np.percentile(P_c, 75), np.percentile(P_c, 25)], [0, 0], [16, 16], linestyles="--", color="green", lw=1, label="IQR")

plt.ylabel("Relative Frequency [%]")
plt.xlabel("")

plt.legend(frameon=False)

plt.show()

print(np.mean(P_c), np.std(P_c))

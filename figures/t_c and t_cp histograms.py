import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

'''
Figure - t_c and t_{CP} distributions
'''


df = pd.read_excel(r"3_double all_.xlsx")   # read double-hyperbolic results .xlsx 


t_c = []

# crossover duration -----------------------------------------------------------
for row in df.itertuples(index=False):

    r = row.Pan / row.CP

    denominator = r / row.tau2 - 1 / row.tau1
    t_cross = (1 - r) / denominator

    t_c.append(t_cross)


t_c = np.asarray(t_c)

#Freedman-Diaconis
width = 2 * (np.percentile(t_c, 75) - np.percentile(t_c, 25)) * len(t_c)**(-1/3)
n = (max(t_c) - min(t_c)) / width

width_tau = 2 * (np.percentile(df["tau1"], 75) - np.percentile(df["tau1"], 25)) * len(df["tau1"])**(-1/3)
n_tau = (max(df["tau1"]) - min(df["tau1"])) / width_tau


t_cp = []
Pan_contr = []
CP_contr = []

# time-to-exhaustion at CP -----------------------------------------------------------
for row in df.itertuples(index=False):

    t_CP = (row.tau1*((row.Pan-row.CP))+np.sqrt(row.tau1**2*((row.Pan-row.CP))**2+4*row.tau1*row.tau2*row.Pan*row.CP))/(2*row.CP)

    # collecting relative contributions of P_{fast}(t) and P_{slow}(t)
    Pan = (row.Pan / (1+t_CP/row.tau1)) / (row.Pan / (1+t_CP/row.tau1) + row.CP / (1+t_CP/row.tau2))

    CP = (row.CP / (1+t_CP/row.tau2)) / (row.Pan / (1+t_CP/row.tau1) + row.CP / (1+t_CP/row.tau2))

    Pan_contr.append(Pan)
    CP_contr.append(CP)

    if t_CP < 1e4:
        t_cp.append(t_CP)
    else:
        continue


t_cp = np.asarray(t_cp)

# Freedman-Diaconis
width_tcp = 2 * (np.percentile(t_cp, 75) - np.percentile(t_cp, 25)) * len(t_cp)**(-1/3)     
n_tcp = (max(t_cp) - min(t_cp)) / width_tcp


plt.rcParams["font.size"] = 11


fig, ax = plt.subplots(1, 2, figsize=(10, 4))

sns.histplot(t_c[np.isfinite(t_c)], bins=np.round(int(n), decimals=0), label=r"$t_c$", alpha=0.6, stat="percent", ax=ax[0])
sns.histplot(df["tau1"], bins=np.round(int(n_tau), decimals=0), label=r"$\tau_1$", alpha=0.6, stat="frequency", ax=ax[0])

ax[0].vlines(np.median(t_c), 0, 24, linestyles="--", color="red", lw=1, label="median")
ax[0].vlines([np.percentile(t_c, 75), np.percentile(t_c, 25)], 0, 24, linestyles="--", color="green", lw=1, label="IQR")

ax[0].set_ylabel("Relative Frequency [%]")
ax[0].set_xlabel("")
ax[0].legend(frameon=False)

ax[0].text(-0.08, 1.08, "a", transform=ax[0].transAxes, fontsize=11, va="top", fontweight="bold")


sns.histplot(t_cp[np.isfinite(t_cp)], bins=np.round(int(n), decimals=0), alpha=0.6, stat="percent", ax=ax[1], label=r"$t_{CP}$")

ax[1].vlines(np.median(t_cp), 0, 35, linestyles="--", color="red", lw=1, label="median")
ax[1].vlines([np.percentile(t_cp, 75), np.percentile(t_cp, 25)], 0, 35, linestyles="--", color="green", lw=1, label="IQR")

ax[1].set_ylabel("Relative Frequency [%]")
ax[1].set_xlabel("")
ax[1].legend(frameon=False)


ax[1].text(-0.08, 1.08, "b", transform=ax[1].transAxes,fontsize=11, va="top", fontweight="bold")

plt.tight_layout()

plt.show()

print(np.percentile(t_cp, 75), np.percentile(t_cp, 25), np.median(t_cp))
print(np.percentile(t_c, 75), np.percentile(t_c, 25), np.median(t_c))

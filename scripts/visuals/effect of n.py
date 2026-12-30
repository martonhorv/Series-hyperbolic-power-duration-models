import matplotlib.pyplot as plt
import numpy as np

'''
Figure - effect of n on a single power component
'''

Pan = 1000
CP = 0
tau = 30

t_fit = np.linspace(1, 1000, 10000)

n = np.linspace(.8, 2, 7)

plt.rcParams["font.size"] = 11


fig, (ax2, ax1) = plt.subplots(1, 2, figsize=(10, 4))


ax1.plot(t_fit, CP+Pan/(1+(t_fit/tau)**0), ls='--', label=r'$n_i=0$')

for n_i in n:
    ax1.plot(t_fit, CP+Pan/(1+(t_fit/tau)**n_i), ls='-', label=rf'$n_i={n_i:.1f}$')

ax1.plot(t_fit, CP+Pan/(1+(t_fit/tau)**10000), ls='--', label=r'$n_i\to\infty$')

#ax1.set_ylabel(r'$P_k\,(t)$ [W]')
ax1.set_xlabel(r"$t$ [s]")
ax1.legend(fontsize=10, frameon=False, loc="upper left", bbox_to_anchor=(1.02, 1))
ax1.spines["right"].set_color("none")
ax1.spines["top"].set_color("none")
ax1.text(-0.08, 1.08, "b", transform=ax1.transAxes, fontsize=12, va="top", fontweight="bold")



ax2.plot(t_fit, CP+Pan/(1+(t_fit/tau)**0), ls='--', label=r'$n_i=0$')

for n_i in n:
    ax2.plot(t_fit, CP+Pan/(1+(t_fit/tau)**n_i), ls='-', label=rf'$n_i={n_i:.1f}$')

ax2.plot(t_fit, CP+Pan/(1+(t_fit/tau)**10000), ls='--', label=r'$n_i\to\infty$')

ax2.set_xscale('symlog', linthresh=1)
ax2.set_ylabel(r'$P_k\,(t)$ [W]')
ax2.set_xlabel(r"$t$ [s]")
#ax2.legend(fontsize=10, frameon=False, loc='upper right')
ax2.spines["right"].set_color("none")
ax2.spines["top"].set_color("none")
ax2.text(-0.08, 1.08, "a", transform=ax2.transAxes, fontsize=12, va="top", fontweight="bold")

ax2.set_xticks([1, 10, 100, 1000])
ax2.set_xticklabels([1, 10, 100, 1000])


plt.tight_layout()

plt.show()

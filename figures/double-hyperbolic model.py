import matplotlib.pyplot as plt
import numpy as np

'''
Figure - illustration of the double-hyperbolic power-duration model
'''


# duration grid
t = np.geomspace(0.01, 1e7, 10**6)

# example parameters
P1 = 1016
tau1 = 15.8	
P2 = 231	
tau2 = 10951

# aggregate power output
P = P1/(1+t/tau1) + P2/(1+t/tau2)

# fast and slow components
fast = P1/(1+t/tau1) 
slow = P2/(1+t/tau2)

# amplitude ratio
r = P1/P2

# crossover duration
t_c = (1-r) / (r/tau2 - 1/tau1)
print("t_c: ", t_c)

# crossover power
P_c = P1/(1+t_c/tau1) + P2/(1+t_c/tau2)
print("P_c: ", P_c)

# time-to-exhaustion at the nominal nominal CP
t_CP = (tau1*((P1-P2))+np.sqrt(tau1**2*((P1-P2))**2+4*tau1*tau2*P1*P2))/(2*P2)

print("t_CP: ", t_CP)

# relative contribution of the fast component to t(P_2)
print(1-1/(1+t_CP/tau2))


plt.rcParams["font.size"] = 11


fig, (ax2, ax1) = plt.subplots(1, 2, figsize=(10, 4))

# left panel
ax2.vlines(tau1, 0, P1/2, linestyles='--', color="dimgray", alpha=.7)
ax2.vlines(tau2, 0, P2/2, linestyles='--', color="dimgray", alpha=.7)
ax2.hlines(P2/2, 0, tau2, linestyles='--', color="dimgray", alpha=.7)
ax2.hlines(P1/2, 0, tau1, linestyles='--', color="dimgray", alpha=.7)
ax2.scatter(tau1, P1/2, c="tab:red")
ax2.scatter(tau2, P2/2, c="tab:purple")
ax2.text(tau1, P1/2, r"  $(\tau_1, \frac{P_{1}}{2})$", va="bottom", color="tab:red")
ax2.text(tau2, P2/2, r"  $(\tau_2, \frac{P_2}{2})$", va="bottom", color="tab:purple")
ax2.plot(t, fast, label=r"$P_\mathrm{fast}(t)$", c="tab:red")
ax2.plot(t, slow, label=r"$P_\mathrm{slow}(t)$", c="tab:purple")

ax2.set_ylabel(r"$P(t)$ [W]")
ax2.set_xlabel(r"$t$ [s]")
ax2.set_xscale('symlog', linthresh=.01)
ax2.set_yticks([P2/2, P2, P1/2, P1, 1350])
ax2.set_yticklabels([r"$\frac{P_2}{2}$", r"$P_2$", r"$\frac{P_{1}}{2}$", r"$P_{1}$", ""])
ax2.set_xticks([ tau1, tau2])
ax2.set_xticklabels([ r"$\tau_1$", r"$\tau_2$"])
ax2.spines["right"].set_color("none")
ax2.spines["top"].set_color("none")
ax2.set_ylim(0, 1350)
ax2.set_xlim(.1, 10**6)
ax2.legend(loc='upper right', frameon=False, fontsize=10)
ax2.text(-0.08, 1.08, "a", transform=ax2.transAxes, fontsize=12, va="top", fontweight="bold")


# right Panel
ax1.vlines(tau1, 0, P1/2+P2/(1+tau1/tau2), linestyles=':', color="dimgray", alpha=.7)
ax1.vlines(tau2, 0, P2/2+P1/(1+tau2/tau1), linestyles=':', color="dimgray", alpha=.7)
ax1.scatter(tau1, P1/2, c="tab:red")
ax1.scatter(tau2, P2/2, c="tab:purple")
ax1.vlines(t_c, 0, P_c, linestyles='--', color="dimgray", alpha=.7)
ax1.vlines(t_CP, 0, P2, linestyles='--', color="dimgray", alpha=.7)
ax1.hlines(P_c, 0, t_c, linestyles='--', color="dimgray", alpha=.7)
ax1.hlines(P2, 0, t_CP, linestyles='--', color="dimgray", alpha=.7)
ax1.plot(t, P, label=r"$P(t)$", color="tab:blue")
ax1.plot(t, fast, label=r"$P_\mathrm{fast}(t)$", c="tab:red", ls=":")
ax1.plot(t, slow, label=r"$P_\mathrm{slow}(t)$", c="tab:purple", ls=":")
ax1.set_xlabel(r"$t$ [s]")
#ax1.set_ylabel(r"$P(t)$ [W]")

ax1.set_xscale('symlog', linthresh=.01)
ax1.set_yticks([P2, P_c, P1+P2, 1350])
ax1.set_yticklabels([r"$P_2$", r"$P_c$", r"$P_{max}$", ""])
ax1.set_xticks([ tau1, t_c, t_CP, tau2])
ax1.set_xticklabels([ r"$\tau_1$", r"$t_c$", r"$t_{CP}$", r"$\tau_2$"])
ax1.spines["right"].set_color("none")
ax1.spines["top"].set_color("none")
ax1.set_ylim(0, 1350)
ax1.set_xlim(.1, 10**6)
ax1.legend(loc='upper right', frameon=False, fontsize=10)
ax1.text(-0.08, 1.08, "b", transform=ax1.transAxes, fontsize=12, va="top", fontweight="bold")

plt.tight_layout()

plt.show()
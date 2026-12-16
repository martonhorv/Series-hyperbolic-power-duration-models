import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from scipy.optimize import least_squares


plt.rcParams.update({'font.size': 11})


fig, ((ax3, ax4), (ax1, ax2), (ax5, ax6)) = plt.subplots(3, 2, figsize=(10, 12))

# subplot a ------------------

CP = 1.2
W = 1.2
k = -0.25

def power(t):
    return CP + W / (t - k)


ax3.set_xlim(-0.5, 5)
ax3.set_ylim(0, 8)

ax3.spines["top"].set_visible(False)
ax3.spines["right"].set_visible(False)
ax3.spines["left"].set_position("zero")

ax3.set_yticks([])
ax3.set_xticks([k])
ax3.set_xticklabels([r"$k$"])

ax3.get_xticklabels()[0].set_color("green")
ax3.get_xticklabels()[0].set_fontsize(13)
ax3.xaxis.get_major_ticks()[0].tick1line.set_visible(False)

ax3.set_xlabel("Duration [s]")
ax3.set_xlabel(r"$t$ [s]")

ax3.set_ylabel(r"$P(t)$ [W]", labelpad=30)

ax3.fill_between([k, 5], 0, CP, color="blue", alpha=0.1, lw=0)


for t_i in [0.25, 0.5, 1.0, 2.0]:

    w = t_i - k
    h = power(t_i) - CP

    ax3.add_patch(Rectangle((k, CP), w, h, facecolor=(1, 0, 0, 0.25), edgecolor=(1, 0, 0, 0.25), hatch="/", lw=0))

    ax3.add_patch(Rectangle((k, CP), w, h, fill=False, edgecolor="red", lw=1.5))


t = np.linspace(k + 0.15, 5, 2000)

ax3.plot(t, power(t), color="black", lw=1.5)

ax3.plot([k, 5], [CP, CP], color="tab:blue", ls="--", lw=1.5)

ax3.axvline(k, color="green", ls="--", lw=1.5)

ax3.text(-0.08, 1.08, "a", transform=ax3.transAxes, fontsize=11, va="top", fontweight="bold")

ax3.text(1.4, 4.0, r"$W'$", color="red", fontsize=11)

start = (1.44, 3.85)

targets = [(0.15, 3.32), (0.34, 2.56), (0.63, 1.93), (1.20, 1.52)]

for target in targets:
    ax3.annotate("", xy=target, xytext=start, arrowprops=dict(arrowstyle="->", ls="--", color="black", lw=1))



# subplot b -----------------------------

t = np.geomspace(1, 10000, 1000)

tau = 30

P = 300 + 1200/(1+t/tau)


ax4.hlines(300, min(t), max(t), ls='--')

ax4.scatter(tau, 300+1200/2, c='red', s=30)
ax4.vlines(tau, 0, 300+1200/2, linestyles='--', colors='red')
ax4.hlines(900, 0, tau, linestyles='--', colors='red')
ax4.text(tau, 300+1200/2, r"$(\tau, CP+\frac{P_{an}}{2})$", va="bottom", color="red")

ax4.plot(t, P, color='black')

ax4.plot(t, P, color='black', ls="--")


ax4.set_xlabel(r'$t$ [s]')

ax4.set_ylim(0, 2000)
ax4.set_xscale('symlog', linthresh=0.01)

ax4.spines['right'].set_color('none')
ax4.spines['top'].set_color('none')

ax4.set_xticks([1, 10, tau, 100, 1000, 10000])
ax4.set_xticklabels([ r"$10^0$" , r"$10^1$", r'$\tau$', r"$10^2$", r"$10^3$", r"$10^4$"]) 

ax4.set_yticks([300, 900, 1500, 2000])
ax4.set_yticklabels([r"$CP$", r"$\frac{P_{an}}{2}$" ,r"$P_{max}$", ""])
ax4.get_xticklabels()[2].set_color('red')
ax4.get_yticklabels()[1].set_color('red')
ax4.get_yticklabels()[0].set_color('tab:blue')


ax4.set_xlim(1, 10000)

ax4.text(-0.08, 1.08, "b", transform=ax4.transAxes, fontsize=11, va="top", fontweight="bold")


# subplot c, d ------------------------------------

# Morton's 3-p model 
def model(x, t):

    Pan = x[0]
    tau = x[1]

    CP = x[2]

    return Pan/(1+(t/tau)) + CP

# cost function 1
def residuals(x, t, y):
    return (model(x, t) - y)/y
    #return model(x, t) - y


time = np.array([1, 5, 10, 30, 60, 300, 600, 1200, 1800, 3600, 7200, 10800, 14400])

power = np.array([2199.0, 1962.2, 1796.3, 1261.0, 946.1, 555.6, 516.4, 464.5, 445.2, 401.0, 363.8, 349.1, 348.5])


all_results = {}

mae_list=[]
rmse_list = []


for i in range(2, 13):

    mask = np.arange(len(time)) <= i

    if len(mask) <= 2:
        continue


    res = least_squares(residuals, x0=[1500, 20, 300], args=(time[mask], power[mask]), bounds=([0, 0, 0], [np.inf, np.inf, np.inf]), method="trf", loss="linear", verbose=0)

    x_opt = res.x


    t_fine = np.geomspace(1, 1e5, 1000)

    P_hat = model(x_opt, np.geomspace(1, 1e5, 1000))

    P_hat_mask = model(x_opt, time[mask])

    resid = P_hat_mask - power[mask]


    ax1.scatter(time, power, marker="x")

    ax1.plot(t_fine, P_hat, ls=':')

    ax2.plot(time[mask], resid, ls=":")


    P_hat = model(x_opt, time[mask])

    rmse = np.sqrt(np.sum((P_hat-power[mask])**2)/(len(P_hat)))
    mae = np.mean(np.abs(P_hat - power[mask]))
        

    mae_list.append(mae)
    rmse_list.append(rmse)

    i = i + 1




ax1.set_xscale('symlog', linthresh=1)
ax1.set_xlabel(r"$t$ [s]")
ax1.set_ylabel(r"$P(t)$ [W]")
ax1.text(-0.08, 1.08, "c", transform=ax1.transAxes, fontsize=11, va="top", fontweight="bold")

ax2.set_xlabel(r"$t$ [s]")
ax2.set_ylabel(r"$P(t_i)-P_i$ [W]")
ax2.set_xscale('symlog', linthresh=1)
ax2.text(-0.08, 1.08, "d", transform=ax2.transAxes, fontsize=11, va="top", fontweight="bold")



# cost function 2
def residuals2(x, t, y):
    return (model(x, t) - y)/y
            


res = least_squares(residuals, args=[time, power], x0=[1500, 20, 400], method="trf", loss='linear')

x_opt = res.x

t_fine = np.geomspace(1, max(time), 1000)

fit = model(x_opt, t_fine)


res2 = least_squares(residuals2, args=[time, power], x0=[1500, 20, 400], method="trf", loss='linear')

x_opt2 = res2.x

fit2 = model(x_opt2, t_fine)



# subplot e --------------------------------
ax5.scatter(time, power, marker="x")
ax5.plot(t_fine, fit, label=r"$P_{an}=$" rf"${x_opt[0]:.0f}$ W, $\tau={x_opt[1]:.1f}$ s, $CP={x_opt[2]:.0f}$ W", ls='--', c='tab:red')

ax5.legend(frameon=False, fontsize=10, loc="upper right")
ax5.set_xscale('symlog', linthresh=1)

ax5.text(-0.08, 1.08, "e", transform=ax5.transAxes, fontsize=11, va="top", fontweight="bold")

ax5.text(.7, .75, r"$\min \sum_i (P(t_i)-P_i)^2$", transform=ax5.transAxes, fontsize=11, va="top", ha="center", fontweight="bold")
ax5.set_xlabel(r"$t$ [s]")
ax5.set_ylabel(r"$P(t)$ [W]")


# subplot f ------------------------------
ax6.scatter(time, power, marker="x")
ax6.plot(t_fine, fit2, label=r"$P_{an}=$" rf"${x_opt2[0]:.0f}$ W, $\tau={x_opt2[1]:.1f}$ s, $CP={x_opt2[2]:.0f}$ W", ls='--', c='tab:red')

ax6.legend(frameon=False, fontsize=10, loc="upper right")
ax6.set_xscale('symlog', linthresh=1)

ax6.text(-0.08, 1.08, "f", transform=ax6.transAxes, fontsize=11, va="top", fontweight="bold")

ax6.text(.7, .75, r"$\min \sum_i \frac{(P(t_i)-P_i)^2}{P_i^2}$", transform=ax6.transAxes, fontsize=11, va="top", ha="center")

ax6.set_xlabel(r"$t$ [s]")

fig.tight_layout()

plt.show()

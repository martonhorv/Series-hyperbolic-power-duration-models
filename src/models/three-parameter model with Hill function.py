def threep_hill_model(x, t):
    """
    Three-parameter model with Hill coefficient.

    Parameters
    ----------
    x : array-like
        Model parameter vector [P_an, tau, CP, n].
    t : array-like
        Duration.
    """

    Pan1 = x[0]
    tau1 = x[1]

    CP = x[2]
    n = x[3]

    return Pan1/(1+(t/tau1)**n) + CP

def threep_hill_model(x, t):
    """
    Three-parameter model with Hill coefficient.

    ---------
    x : array-like
        Parameter vector [P_an, tau, CP, n].
    t : array-like
        Duration.

    Returns
    -------
    array-like
        Predicted power.
    """

    P_an = x[0]
    tau = x[1]

    CP = x[2]
    n = x[3]

    return P_an/(1+(t/tau)**n) + CP

def triple_hyperbolic_model(x, t):

    """
    Triple-hyperbolic power-duration model.
    
    ---------
    x : array-like
        Parameter vector [P_1, tau_1, P_2, tau_2, P_3, tau_3].
    t : array-like
        Duration.

    Returns
    -------
    array-like
        Predicted power.
    """

    P_1 = np.exp(x[0])
    tau_1 = np.exp(x[1])

    P_2 = np.exp(x[2])
    tau_2 = tau_1 + np.exp(x[3])

    P_3 = np.exp(x[4])
    tau_3 = tau_2 + np.exp(x[5])

    return P_1/(1+t/tau_1) + P_2/(1+t/tau_2) + P_3/(1+t/tau_3)

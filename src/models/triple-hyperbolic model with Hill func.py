def triple_Hill_model(x, t):

    """
    Triple-hyperbolic power-duration model with Hill coefficients.
    
    ---------
    x : array-like
        Parameter vector [P_1, tau_1, P_2, tau_2, P_3, tau_3, n_1, n_2, n_3].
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

    n_1 = np.exp(x[6])
    n_2 = np.exp(x[7])

    n_3 = np.exp(x[8])
    
    return P_1/(1+(t/tau_1)**n_1) + P_2/(1+(t/tau_2)**n_2) + P_3/(1+(t/tau_3)**n_3)

def double_hyp_model(x, t):

    """
    Double-hyperbolic power-duration model.
    
    ---------
    x : array-like
        Parameter vector [P_1, tau_1, P_2, tau_2].
    t : array-like
        Duration.

    Returns
    -------
    array-like
        Predicted power.
    """

    P_1 = x[0]
    tau_1 = x[1]

    P_2 = x[2]
    tau_2 = tau_1 + x[3]

    return P_1/(1+t/tau_1) + P_2/(1+t/tau_2)

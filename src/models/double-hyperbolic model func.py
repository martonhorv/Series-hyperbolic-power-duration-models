def double_Hill_model(x, t):

    '''
    Double-hyperbolic power-duration model with Hill coefficients
    
    ---------
    x : array-like
        Model parameter vector [P_1, tau_1, P_2, tau_2, n_1, n_2].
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
    tau_2 = tau1 + x[3]

    n_1 = x[4]
    n_2 = x[5]

    return P_1/(1+(t/tau_1)**n_1) + P_2/(1+(t/tau_2)**n_2)

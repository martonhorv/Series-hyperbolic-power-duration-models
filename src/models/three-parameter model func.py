def threep_model(x, t):

    """
    Three-parameter power-duration model.
    - Morton's model in reparametrized form.
    
    ---------
    x : array-like
        Parameter vector [P_an, tau, CP].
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

    return P_an/(1+(t/tau)) + CP

import numpy as np
import pandas as pd
from scipy.optimize import least_squares


# Three-parameter model with Hill coefficient

# add paths
input_excel =  r"mmp_profiles.xlsx"     
sheet_name = "Sheet1"
output_excel = r"output.xlsx"
residual_excel = r"residuals.xlsx"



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


def residuals(x, t, y):
    return threep_hill_model(x, t) - y



df = pd.read_excel(input_excel, sheet_name=sheet_name)

t_all = df["time"]


summary_rows = []
correlation_sheets = {}


# filter included durations
time_values = [1, 2, 4, 7, 14, 28, 56, 112, 225, 450, 900, 1800, 3600, 7200, 10800]


residual_df = {"time": time_values}


for subject in df.columns[1:]: 

    P_all = df[subject]

    mask_t = t_all[t_all.isin(time_values)].index  

    t = t_all[mask_t]
    P_t = P_all[mask_t]

    try:
        
        x0 = [1000, 15, 400, .8]

        res = least_squares(residuals, x0=x0, args=(t, P_t), method="trf", loss="linear", verbose=0, bounds=([0, 0, 0, 0], [np.inf, np.inf, np.inf, np.inf]))

        x_opt = res.x

        P_fit_t = threep_hill_model(x_opt, t)

        residual_values = np.full(len(time_values), np.nan)

        residual_values = (P_fit_t-P_t)     

        residual_df[subject] = residual_values


        P_an = x_opt[0]
        tau = x_opt[1]

        CP = x_opt[2]
        n = x_opt[3]


        m = len(P_t)
        p = len(x_opt)


        sigma2 = np.sum(res.fun**2)/(m-p)

        J = res.jac

        JTJ = J.T @ J

        rank = np.linalg.matrix_rank(J)

        cov = sigma2 * np.linalg.pinv(JTJ)


        se = np.sqrt(np.diag(cov))

        corr = cov / np.outer(se, se)

        RMSE = np.sqrt(np.mean((P_t-P_fit_t)**2))
        MAE = np.mean(np.abs(P_t - P_fit_t))
        RMSRE = np.sqrt(np.mean(((P_t - P_fit_t) / P_t)**2))
        MARE = np.mean(np.abs((P_t - P_fit_t) / P_t))


        summary_rows.append({
            "Subject": subject,
            "1-s power": max(P_t),
            "P_an": P_an,
            "tau": tau,
            "CP": CP,
            "n": n,
            "SE_Pan": se[0],
            "SE_tau": se[1],
            "SE_CP": se[2],
            "SE_n": se[3],

            "RMSE":RMSE,
            "MAE": MAE,
            "RMSRE": RMSRE,
            "MARE": MARE,

            "Rank": rank,
            "Max correlation":np.max(np.abs(corr[np.triu_indices(p,1)])),
        })

        corr_df = pd.DataFrame(
            corr,
            columns=[
                "P_an",
                "tau",
                "CP",
                "n"
            ],
            index=[
                "P_an",
                "tau",
                "CP",
                "n"
            ]
        )

        correlation_sheets[subject] = corr_df
    

    except Exception as e:
        print(f"Failed: {subject}")
        print(e)


summary_df = pd.DataFrame(summary_rows)


residual_df = pd.DataFrame(residual_df)


with pd.ExcelWriter(output_excel, engine="openpyxl") as writer:
    summary_df.to_excel(writer, index=False)

    for subject, corr_df in correlation_sheets.items():
        sheet = (str(subject)[:26]+ "_corr")
        corr_df.to_excel(writer,sheet_name=sheet)

with pd.ExcelWriter(residual_excel, engine="openpyxl") as writer:
    residual_df.to_excel(writer, index=False)

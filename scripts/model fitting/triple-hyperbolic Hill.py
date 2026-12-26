import numpy as np
import pandas as pd
from scipy.optimize import least_squares


# Triple-hyperbolic power-duration model with Hill coefficients

# add paths
input_excel =  r"mmp_profiles.xlsx"     
sheet_name = "Sheet1"
output_excel = r"output.xlsx"
residual_excel = r"residuals.xlsx"


def triple_Hill_model(x, t):

    '''
    Triple-hyperbolic power-duration model with Hill coefficients
    '''

    Pan1 = np.exp(x[0])
    tau1 = np.exp(x[1])

    Pan2 = np.exp(x[2])
    tau2 = tau1 + np.exp(x[3])

    Pan3 = np.exp(x[4])
    tau3 = tau2 + np.exp(x[5])

    n1 = np.exp(x[6])
    n2 = np.exp(x[7])

    n3 = np.exp(x[8])
    
    return Pan1/(1+(t/tau1)**n1) + Pan2/(1+(t/tau2)**n2) + Pan3/(1+(t/tau3)**n3)


def residuals(x, t, y):
    return triple_Hill_model(x, t) - y



df = pd.read_excel(input_excel, sheet_name=sheet_name)

t_all = df["time"]

summary_rows = []
correlation_sheets = {}


time_values = [1, 2, 4, 7, 14, 28, 56, 112, 225, 450, 900, 1800, 3600, 7200, 10800]


residual_df = {"time": time_values}



df_x0 = pd.read_excel(r"double hyperbolic.xlsx")

subject_col = df_x0.columns[0]

df_x0 = df_x0.set_index(subject_col)



for subject in df.columns[1:]: 

    P_all = df[subject]


    mask_t = t_all[t_all.isin(time_values)].index  

    t = t_all[mask_t]
    P_t = P_all[mask_t]

    try:


        x0_df = df_x0.loc[subject, ["P1", "tau1", "P2", "tau2"]].to_numpy(dtype=float)


        x0 = np.log([x0_df[0], x0_df[1], x0_df[2], x0_df[3], 100, 20000, 0.1, 2, 4]) 


        res = least_squares(residuals, x0=x0, args=(t, P_t), method="trf", loss="linear", verbose=0, bounds=([0, 0, 0, 0, 0, 0, -10, -10, -10], [np.inf, np.inf, np.inf, np.inf, np.inf, np.inf, np.inf, np.inf, np.inf]))

        x_opt = res.x

        P_fit_t = triple_Hill_model(x_opt, t)

        
        residual_values = np.full(len(time_values), np.nan)
        residual_values = (P_fit_t-P_t)                    

        residual_df[subject] = residual_values


        Pan1 = np.exp(x_opt[0])
        tau1 = np.exp(x_opt[1])

        Pan2 = np.exp(x_opt[2])
        tau2 = tau1 + np.exp(x_opt[3])

        Pan3 = np.exp(x_opt[4])
        tau3 = tau2 + np.exp(x_opt[5])

        n1 = np.exp(x_opt[6])
        n2 = np.exp(x_opt[7])

        n3 = np.exp(x_opt[8])


        m = len(P_t)
        p = len(x_opt)

        residual_vec = res.fun

        sigma2 = np.sum(residual_vec**2) / (m-p)

        J = res.jac

        JTJ = J.T @ J

        rank = np.linalg.matrix_rank(J)

        try:
            cov = sigma2 * np.linalg.inv(JTJ)

        except np.linalg.LinAlgError:
            cov = sigma2 * np.linalg.pinv(JTJ)

        se = np.sqrt(np.diag(cov))

        corr = cov / np.outer(se, se)

        RMSE = np.sqrt(np.mean((P_t-P_fit_t)**2))
        MAE = np.mean(np.abs(P_t - P_fit_t))
        RMSRE = np.sqrt(np.mean(((P_t - P_fit_t) / P_t)**2))
        MARE = np.mean(np.abs((P_t - P_fit_t) / P_t))

        summary_rows.append({
            "Subject":subject,
            "1-s power": max(P_t),
            "P1":Pan1,
            "tau1":tau1,
            "P2":Pan2,
            "tau2":tau2,
            "P3":Pan3,
            "tau3":tau3,
            "n1": n1,
            "n2": n2,
            "n3": n3,

            "SE_P1": Pan1 * se[0],
            "SE_tau1": tau1 * se[1],
            "SE_P2": Pan2 * se[2],
            "SE_tau2": tau2 * se[3],
            "SE_P3": Pan3 * se[4],
            "SE_tau3": tau3 * se[5],

            "RMSE":RMSE,
            "MAE": MAE,
            "RMSRE": RMSRE,
            "MARE": MARE,
            "Rank":rank,
            "Max correlation":np.max(np.abs(corr[np.triu_indices(p,1)])),
        })

        corr_df = pd.DataFrame(
            corr,
            columns=[
                "P1",
                "tau1",
                "P2",
                "tau2",
                "P3",
                "tau3",
                "n1",
                "n2",
                "n3"
            ],
            index=[
                "P1",
                "tau1",
                "P2",
                "tau2",
                "P3",
                "tau3",
                "n1",
                "n2",
                "n3"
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

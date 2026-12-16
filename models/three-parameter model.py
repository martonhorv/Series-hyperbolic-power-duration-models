import numpy as np
import pandas as pd
from scipy.optimize import least_squares


# 3-P MODEL

# add paths
input_excel =  r"mmps_wide_monotonic_filt_3h.xlsx"     
sheet_name = "Sheet1"
output_excel = r"output_2p.xlsx"
residual_excel = r"residuals_2p.xlsx"



def threep_model(x, t):

    Pan1 = x[0]
    tau1 = x[1]

    CP = x[2]

    return Pan1/(1+(t/tau1)) + CP


def residuals(x, t, y):
    return threep_model(x, t) - y


df = pd.read_excel(input_excel, sheet_name=sheet_name)

t_all = pd.to_numeric(df.iloc[:,0],errors="coerce")

summary_rows = []
correlation_sheets = {}


# filter included durations 
time_values = [1, 2, 3, 5, 7, 11, 16, 25, 37, 55, 83, 125, 190, 280, 420, 630, 960, 1440, 2160, 3240, 4800, 7200, 10800]

time_values = [1, 2, 3, 4, 5, 6, 7, 9, 11, 14, 17, 22, 27, 34, 43, 53, 66, 83, 104, 130, 160, 200, 255, 320, 395, 495, 600, 780, 960, 1200, 1500, 1860, 2340, 2940, 3660, 4620, 5760, 7200, 10800]

time_values = [1, 2, 4, 7, 14, 28, 56, 112, 225, 450, 900, 1800, 3600, 7200, 10800]


mask_t = t_all[t_all.isin(time_values)].index 

print(mask_t)

#time_values=t_all


residual_df = {"time": time_values}



for subject in df.columns[1:]: 

    P_all = pd.to_numeric(df[subject], errors="coerce").values

    mask_t = t_all[t_all.isin(time_values)].index       # indices of included durations


    t = t_all[mask_t]
    P_t = P_all[mask_t]


    try:
        
        x0 = [1000, 15, 400]

        res = least_squares(residuals, x0=x0, args=(t, P_t), method="trf", loss="linear", verbose=0, bounds=([0, 0, 0], [np.inf]*3))

        x_opt = res.x

        P_fit_t = threep_model(x_opt, t)

        residual_values = np.full(len(time_values), np.nan)

        residual_values = (P_fit_t-P_t)                       

        residual_df[subject] = residual_values


        Pan1 = x_opt[0]
        tau1 = x_opt[1]

        CP = x_opt[2]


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
            "Pan": Pan1,
            "tau": tau1,
            "CP": CP,
            "SE_Pan": se[0],
            "SE_tau": se[1],
            "SE_CP": se[2],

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
                "Pan",
                "tau",
                "CP",
            ],
            index=[
                "Pan",
                "tau",
                "CP",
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



<h2>Modeling the power-duration relationship as the aggregate of hyperbolic and sigmoidal components</h2>

The shared code belongs to the research paper *"A smooth four-parameter power–duration model describing performance decline beyond the critical power asymptote"*.
In this paper, we argue that power-duration models with non-zero power asymptotes provide limited local approximations to the power-duration relationship, becoming inaccurate over longer duration windows. We show that the power-duration relationship is better described as the superposition of hyperbolas, especially using the double-hyperbolic power-duration model. Furthermore, we derive a generalized formula representing a family of smooth power-duration models. Notably, we evaluate higher-order power-duration models with increased complexity through additional timescales (i.e., the triple-hyperbolic model) and by modifying the functional form of the underlying components (i.e., double- and triple-hyperbolic models with Hill coefficients). 

<h3>Main findings</h3>

Relaxing the assumption of a non-zero power asymptote improves model fit to power-duration observations, while providing a mathematical description more consistent with our current understanding of physiology. With only four parameters, the double-hyperbolic model offered the most favorable balance between model fit and complexity among the evaluated smooth power-duration models. Moreover, it allowed *critical power* ($CP$) to be interpreted as a nominal fresh-state capacity rather than a constant power asymptote, thereby providing a finite time-to-exhaustion at the nominal critical power ($t_{CP}$). Although introducing Hill coefficients further improved in-sample fit, the associated loss of physiological interpretability limits the practical usefulness of these parameters. Furthermore, unique information in power-duration data, spanning durations from 1 s to 3 h, did not support introducing timescales beyond two.

<h3>Evaluated power-duration models</h3>

| Model | Equation | Implementation |
|:------|:---------|:-----------|
| Three-parameter model | $P(t)=\frac{P_{an}}{1+t/\tau}+CP=\frac{W'}{t+\tau}+CP$ | `src/models/three-parameter model func.py` |
| Three-parameter model with Hill coefficient | $P(t)=\frac{P_{an}}{1+(t/\tau)^{n}}+CP$ |`src/models/three-parameter model with Hill func.py` |
| Double-hyperbolic model| $P(t)=\frac{P_{1}}{1+t/\tau_1}+\frac{P_{2}}{1+t/\tau_2}$ | `src/models/double-hyperbolic model func.py` |
| Double-hyperbolic model with Hill coefficients | $P(t)=\frac{P_{1}}{1+(t/\tau_1)^{n_1}}+\frac{P_{2}}{1+(t/\tau_2)^{n_2}}$ | `src/models/double-hyperbolic model with Hill func.py` |
| Triple-hyperbolic model | $P(t)=\frac{P_{1}}{1+t/\tau_1}+\frac{P_{2}}{1+t/\tau_2}+\frac{P_3}{1+t/\tau_3}$ | `src/models/triple-hyperbolic model func.py` |
| Triple-hyperbolic model with Hill coefficients | $P(t)=\frac{P_{1}}{1+(t/\tau_1)^{n_1}}+\frac{P_{2}}{1+(t/\tau_2)^{n_2}}+\frac{P_{3}}{1+(t/\tau_3)^{n_3}}$ | `src/models/triple-hyperbolic model with Hill func.py` |


The Hill coefficient ($n_i$) refers to the exponent in the concentration-response model developed by Archibald Vivian Hill in 1910 [1].
For detailed insights, see e.g., [2-4]. 

For details on model derivation and evaluation, see the manuscript. All model functions are available in `src/models/`. Workflow implementations are available in `scripts/model fitting` for each model.

<h3>Novel features</h3>

Describing the power-duration relationship as an aggregate of hyperbolic processes allows analytical derivation of key features, such as time-to-exhaustion at the nominal critical power ($t_{CP}$), the crossover duration ($t_c$), and the crossover power ($P_c$). 

| Formula | Interpretation |
|:---------|:-----------|
| $t_{CP}=\frac{\tau_1(r-1)+\sqrt{\tau_1^2(r-1)^2+4\tau_1\tau_2r}}{2}$ | Time-to-exhaustion at the nominal critical power | 
| $t_c=\frac{W'_1\tau_2-W'_2\tau_1}{W'_2-W'_1}$ | Crossover duration: the duration where the contributions of the two hyperbolas are equal | 
| $P_c=2\frac{W'_2-W'_1}{\tau_2-\tau_1}$ | Power output associated with the crossover duration | 

$r=P_1/P_2$, $W'_1=P_1\tau_1$, and $W'_2=P_2\tau_2$.


<h3>Requirements</h3>

All code for model fitting and visualisations was written using Python (version 3.12). The following libraries were used: matplotlib (3.10.3), numpy (2.3.5), pandas (2.3.3), pathlib (1.0.1), scipy (1.16.3), and seaborn (0.13.2).

<h3>Structure</h3>

| Folder | Description |
|:------|:---------|
| `data` | Includes an .xlsx file with datasets used for model evaluation at the selected extraction rate (see the manuscript)|
| `figures/main` | Contains figures presented in the main body of the manuscript, including figures in the *Theory development* and *Results* sections |
| `figures/additional` | Contains figures generated during additional analyses | 
| `results` | Includes the outputs from `scripts/model fitting` for each model |
| `scripts/model fitting` | Complete workflows for fitting each evaluated power-duration model |
| `scripts/visuals`| Code used for generating figures |
| `src/models` | Contains functions for each model only |

<h3>Data</h3>

In this project, we utilized data from an open repository of cycling power data [GoldenCheetah OpenData Project](https://osf.io/6hfpz/overview), collected from users of the sports performance analysis software [GoldenCheetah](https://github.com/goldencheetah/goldencheetah) with their permission [5]. For more details on data processing, see the manuscript.


<h3>Authors</h3>

The authors of the research paper are [Marton Horvath](https://www.miun.se/en/personnel/h/martonhorvath/) and [Dan Kuylenstierna](https://www.chalmers.se/personer/danku/). MH performed the coding and created this repository. MH and DK jointly developed the power-duration models included in this repository and also wrote the final version of the manuscript.

<h3>Citation</h3>

Marton, Horvath and Dan, Kuylenstierna. "A smooth four-parameter power–duration model describing performance decline beyond the critical power asymptote." *In review* (2026)

<h3>License</h3>

Software is shared under the MIT License. See the [LICENSE](LICENSE) file for details. Content of the research paper, including figures, as well as the presented theoretical framework and findings, is under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode) license.

<h3>References</h3>

[1] Hill, Archibald Vivian. "The possible effects of the aggregation of the molecules of hemoglobin on its dissociation curves." j. physiol. 40 (1910): iv-vii.

[2] Gesztelyi, Rudolf, et al. "The Hill equation and the origin of quantitative pharmacology." Archive for history of exact sciences 66.4 (2012): 427-438.

[3] Frank, Steven A. "Input-output relations in biological systems: measurement, information and the Hill equation." Biology direct 8.1 (2013): 31.

[4] Zhang, Qiang, Sudin Bhattacharya, and Melvin E. Andersen. "Ultrasensitive response motifs: basic amplifiers in molecular signalling networks." Open biology 3.4 (2013): 130031.

[5] Liversedge, M. (2021, December 24). GoldenCheetah OpenData Project. https://doi.org/10.17605/OSF.IO/6HFPZ




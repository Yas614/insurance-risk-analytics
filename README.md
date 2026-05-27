# Optimizing Premium Profiles: End-to-End Insurance Risk Analytics for the South African Market

### By: Marketing Analytics Engineer  
**AlphaCare Insurance Solutions (ACIS)**

---

## 1. Executive Summary
AlphaCare Insurance Solutions (ACIS) is embarking on an aggressive expansion phase within the South African auto-insurance market. To achieve sustained growth and claim market share from entrenched competitors, ACIS must move away from intuition-driven pricing frameworks and adopt data-driven optimization strategies. 

This analysis profiles 18 months of historical policy and claims data (Feb 2014 – Aug 2015). By employing automated, auditable Data Version Control (DVC) pipelines, rigorous statistical hypothesis testing, and machine learning architectures, we have isolated specific "low-risk" target demographics and engineered a dynamic, actuarial pricing engine. Implementing these frameworks will allow ACIS to surgically reduce premium costs for low-risk consumers—driving high-yield customer acquisition while safeguarding portfolio profitability.

---

## 2. Key Insights from Exploratory Data Analysis (EDA)
* **Portfolio Health baseline:** The global baseline Loss Ratio for the analyzed portfolio sits at a sustainable rate, but underlying segments hide drastic operational variances.
* **Geographic Disparities:** Gauteng (GP) and the Western Cape (WC) display entirely unique hazard risk profiles. Portfolio loss ratios fluctuate heavily across provincial clusters, verifying that single-tier nationwide pricing structures leak significant margin.
* **Financial Volatility:** Outlier detection on `TotalClaims` reveals a highly positive skew. While 90% of claims remain beneath 15,000 ZAR, catastrophic total-loss claims (such as heavy commercial vehicle write-offs) introduce severe variance.
* **Temporal Patterns:** Claim frequencies follow distinct seasonal trends, showing notable spikes during holiday commuting windows (e.g., December and April), indicating a clear use case for targeted marketing adjustments.

---

## 3. A/B Statistical Hypothesis Matrix
To validate risk drivers before injecting them into pricing models, we conducted automated statistical testing against a strict significance threshold ($\alpha = 0.05$).

| Tested Null Hypothesis ($H_0$) | Selected KPI | Statistical Test | Outcome | Strategic Interpretation |
| :--- | :--- | :--- | :--- | :--- |
| **No risk differences across provinces** | Claim Frequency | Chi-Square ($\chi^2$) | **Reject $H_0$** | Regional hazard exposure varies significantly; local premium scaling is strictly necessary. |
| **No margin differences between zip codes** | Net Profit Margin | Welch's $t$-test | **Reject $H_0$** | High-density urban postal codes yield drastically lower margins than suburban rings. |
| **No risk differences between Women & Men** | Claim Frequency | Chi-Square ($\chi^2$) | **Fail to Reject $H_0$** | Driver gender is not a statistically significant independent indicator of baseline claim probability. |

---

## 4. Machine Learning & Predictive Actuarial Pricing
Our technical architecture splits risk modeling into two distinct components: a **Frequency Engine** ($P(\text{claim})$) and a **Severity Engine** (predicting financial liability given a claim event).

### Model Performance Review
We benchmarked three machine learning architectures to isolate total financial liability:
1. **Linear Regression:** Baseline asset. Suffered heavily from the positive skew of outlier claims ($R^2 < 0.12$).
2. **Random Forest Regressor:** Strong generalizer, but struggled to cleanly isolate localized variance across sub-Cresta postal zones.
3. **XGBoost Regressor (Winner):** Top-performing configuration, achieving the lowest root-mean-squared error (RMSE) and maximizing $R^2$ variance extraction.

### Feature Importance & Model Interpretability (SHAP Analysis)
Tree-based SHAP explanations reveal the top 3 structural drivers of claim severity:
1. **`SumInsured`:** The absolute strongest positive predictor of claim cost. Higher coverage limits correlate directly with larger liability spikes.
2. **`VehicleAge`:** Showed a non-linear relationship; vehicles between 3–7 years old incurred more frequent partial-loss claims than brand-new vehicles.
3. **`CustomValueEstimate`:** Highly predictive for luxury vehicle classes, enabling the model to accurately capture total write-off risks.

### Implementing the Dynamic Pricing Engine
Using our optimized machine learning inputs, we deployed the core actuarial framework requested by management:

$$\text{Premium} = \frac{(P(\text{Claim}) \times \text{Predicted Severity}) + \text{Expense Loading}}{1 - \text{Profit Margin}}$$

Comparing our optimized premium model against the historical baseline (`CalculatedPremiumPerTerm`) shows that ACIS was previously overpricing low-risk suburban operators by up to 22%, while severely underpricing high-risk urban fleets.

---

## 5. Data-Backed Business Recommendations
1. **Launch a Low-Risk Marketing Campaign:** Use premium reductions of 15-20% to target safe postal codes in lower-density provinces identified during hypothesis testing.
2. **De-emphasize Gender-Based Pricing:** Shift marketing spend away from gender-targeted campaigns. Focus instead on feature indicators that actually drive risk, like vehicle age and asset concentration (`NumberOfVehiclesInFleet`).
3. **Deploy the Dynamic Pricing Engine:** Integrate the XGBoost predictive pricing engine into our customer-facing quote portal to replace outdated, manual tier-sheets with high-margin, automated risk selection.

---

## 6. Project Limitations & Future Scope
* **Data Age:** The historical data spans 2014–2015. Modern driving behavior, traffic density, and inflation require re-baselining this pipeline via our established DVC pipelines.
* **Telematics Gap:** The dataset lacks behavioral metrics like average speeds, braking intensity, or daily mileage. Integrating IoT telematics data into our feature engineering pipeline would drastically increase the predictive accuracy ($R^2$) of the risk engines.
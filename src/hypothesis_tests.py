import pandas as pd
from scipy import stats


def test_claim_frequency_chi2(df: pd.DataFrame, group_col: str, cat_a: str, cat_b: str):
    """Runs a Chi-Squared test of independence for claim frequency between two groups."""
    sub_df = df[df[group_col].isin([cat_a, cat_b])]
    contingency = pd.crosstab(sub_df[group_col], sub_df["HasClaim"])
    chi2, p_val, _, _ = stats.chi2_contingency(contingency)
    return chi2, p_val


def test_numerical_metric_ttest(
    df: pd.DataFrame, group_col: str, cat_a: str, cat_b: str, metric_col: str
):
    """Runs a Welch's t-test for a numerical metric (Margin or Severity) between two groups."""
    group_a = df[df[group_col] == cat_a][metric_col].dropna()
    group_b = df[df[group_col] == cat_b][metric_col].dropna()

    t_stat, p_val = stats.ttest_ind(group_a, group_b, equal_var=False)
    return t_stat, p_val
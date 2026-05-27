import pandas as pd
import numpy as np
from pathlib import Path

# This finds the absolute path to your project root dynamically
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "MachineLearningRating_v3.txt"

def load_data(path: Path = DATA_PATH, nrows=None) -> pd.DataFrame:
    # Ensure the path is treated as a Path object
    path = Path(path)
    
    if not path.exists():
        raise FileNotFoundError(f"Data file not found at: {path.resolve()}")

    df = pd.read_csv(
        path,
        sep="|",
        low_memory=False,
        nrows=nrows
    )
    
    # Parse date
    df["TransactionMonth"] = pd.to_datetime(
        df["TransactionMonth"], errors="coerce"
    )
    
    # Numeric coercion for key financials
    for col in ["TotalPremium", "TotalClaims", "CalculatedPremiumPerTerm",
                "CustomValueEstimate", "SumInsured"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        
    # Derived KPIs (with safe division by replacing 0 with NaN)
    df["LossRatio"] = df["TotalClaims"] / df["TotalPremium"].replace(0, np.nan)
    df["Margin"] = df["TotalPremium"] - df["TotalClaims"]
    df["HasClaim"] = (df["TotalClaims"] > 0).astype(int)
    
    
    return df
def get_dtypes_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Returns a summary of data types and missing values for each column."""
    summary = pd.DataFrame(
        {
            "Data Type": df.dtypes,
            "Missing Values": df.isnull().sum(),
            "Missing %": (df.isnull().sum() / len(df) * 100).round(2),
        }
    )
    return summary
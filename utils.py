import pandas as pd
import os

CLEAN_PATH = "data/cleaned/"

def load_csv(filename: str) -> pd.DataFrame:
    """
    Load a cleaned CSV file from CLEAN_PATH.
    Returns a pandas DataFrame.
    """
    filepath = os.path.join(CLEAN_PATH, filename)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"{filename} not found in {CLEAN_PATH}")
    df = pd.read_csv(filepath)
    print(f"✔ Loaded {filename} | Shape: {df.shape}")
    return df


def safe_get_column(df: pd.DataFrame, keywords: list) -> str:
    """
    Find a column in df whose name contains any of the keywords (case-insensitive).
    Returns the first matching column name or raises ValueError.
    """
    for col in df.columns:
        for kw in keywords:
            if kw.lower() in col.lower():
                return col
    raise ValueError(f"No matching column found for keywords: {keywords}")


def print_head(df: pd.DataFrame, n: int = 5):
    """
    Print the first n rows of a DataFrame with a header.
    """
    print(f"\nShowing first {n} rows:")
    print(df.head(n))


def count_unique(df: pd.DataFrame, column: str) -> int:
    """
    Count unique values in a given column.
    """
    if column not in df.columns:
        raise KeyError(f"{column} not found in DataFrame")
    return df[column].nunique()


def group_and_count(df: pd.DataFrame, group_col: str, count_col: str = None) -> pd.DataFrame:
    """
    Group by group_col and count occurrences.
    If count_col is provided, counts unique values of that column.
    Otherwise, counts rows.
    """
    if group_col not in df.columns:
        raise KeyError(f"{group_col} not found in DataFrame")

    if count_col and count_col in df.columns:
        grouped = df.groupby(group_col)[count_col].nunique().reset_index(name="count")
    else:
        grouped = df.groupby(group_col).size().reset_index(name="count")

    return grouped.sort_values("count", ascending=False)


def merge_safe(df1: pd.DataFrame, df2: pd.DataFrame, key: str, how: str = "inner") -> pd.DataFrame:
    """
    Safely merge two DataFrames on a given key.
    """
    if key not in df1.columns or key not in df2.columns:
        raise KeyError(f"{key} not found in both DataFrames")
    return pd.merge(df1, df2, on=key, how=how)
if __name__ == "__main__":
    print("✔ utils.py loaded successfully!")
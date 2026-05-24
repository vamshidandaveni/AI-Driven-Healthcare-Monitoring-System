import pandas as pd

def load_fit_data(path):
    """
    Reads Google Fit exported data
    """
    df = pd.read_csv(path)
    return df

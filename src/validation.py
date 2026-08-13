import pandas as pd
from sklearn.model_selection import TimeSeriesSplit

def split_temporal(df, date_col="date_reservation", valid_frac=0.2):
    """
    Effectue un split temporel strict sans fuite de données (train_fit / train_val).
    """
    df_sorted = df.sort_values(date_col).reset_index(drop=True)
    cutoff_idx = int(len(df_sorted) * (1 - valid_frac))
    cutoff_date = df_sorted.loc[cutoff_idx, date_col]
    
    train_fit = df_sorted[df_sorted[date_col] < cutoff_date].copy()
    train_val = df_sorted[df_sorted[date_col] >= cutoff_date].copy()
    
    return train_fit, train_val, cutoff_date

def get_time_series_cv(n_splits=5):
    """
    Retourne l'objet TimeSeriesSplit pour la validation par blocs glissants.
    """
    return TimeSeriesSplit(n_splits=n_splits)

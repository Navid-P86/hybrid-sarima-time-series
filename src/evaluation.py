import numpy as np

def calculate_mape(y_true, y_pred):
    """Calculates the Mean Absolute Percentage Error (MAPE)."""
    errors = np.abs((y_true - y_pred) / y_true)
    mape = np.mean(errors) * 100
    return mape
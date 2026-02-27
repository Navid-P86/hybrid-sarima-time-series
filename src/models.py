import statsmodels.api as sm
from arch import arch_model

def fit_sarima_model(series, order, seasonal_order, exog=None):
    """
    Fits a SARIMA(X) model to the provided time series.
    """
    model = sm.tsa.statespace.SARIMAX(
        series,
        exog=exog,
        order=order,
        seasonal_order=seasonal_order,
        enforce_stationarity=False,
        enforce_invertibility=False
    )
    results = model.fit(disp=False)
    return results

def fit_garch_model(residuals, p=1, q=1):
    """
    Fits a GARCH model to the residuals of a time series model.
    """
    am = arch_model(residuals, vol='Garch', p=p, q=q)
    res = am.fit(disp='off')
    return res
# Advanced Time Series Forecasting: Hybrid SARIMA & Volatility Modeling

## Project Overview
This project focuses on advanced time series forecasting using Google Trends data (specifically for "Trench Coat" searches). The analysis utilizes a hybrid approach, combining a **SARIMA** (Seasonal Autoregressive Integrated Moving Average) model with regression, alongside **GARCH** modeling to capture volatility and variance clustering in the residuals.

The original analysis has been refactored into a production-ready Python modular structure to separate data processing, model fitting, and evaluation metrics.

## Repository Structure

```text
├── data/                       # Directory containing the dataset
├── notebooks/                  
│   └── 01_hybrid_sarima_modeling.ipynb  # Primary presentation notebook
├── src/                        # Custom Python modules
│   ├── __init__.py
│   ├── data_processing.py      # Data loading and index preparation
│   ├── ts_utils.py             # Custom autocorrelation (ACF/CCF) utilities
│   ├── visualizations.py       # Reusable plotting functions
│   ├── models.py               # SARIMA and GARCH model fitting logic
│   └── evaluation.py           # Forecasting evaluation metrics (MAPE)
├── README.md
├── requirements.txt            # Project dependencies
└── .gitignore
```


# Methodology & Evaluation

* Modeling: Statsmodels (SARIMAX) and the arch library (arch_model).

* Evaluation: Model accuracy is evaluated using Mean Absolute Percentage Error (MAPE) by comparing exponentiated predicted means against true holdout values.

# How to Run

1. Clone this repository to your local machine.

2. Create a virtual environment and install the dependencies:
```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```

3. Open notebooks/01_hybrid_sarima_modeling.ipynb to view the step-by-step analysis and forecasts.

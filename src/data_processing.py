import pandas as pd

def load_and_prep_data(filepath):
    """Loads the timeline data and parses the dates into an index."""
    # Read the CSV using the provided filepath
    # index_col=0 and parse_dates=True handle the date formatting automatically
    df = pd.read_csv(filepath, index_col=0, parse_dates=True)
    
    return df
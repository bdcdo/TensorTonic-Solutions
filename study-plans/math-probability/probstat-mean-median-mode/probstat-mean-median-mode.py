import numpy as np
from scipy import stats as st

def mean_median_mode(x: list) -> dict:
    """
    Returns mean, median, and mode as Python floats in a dictionary.
    """
    array = np.array(x)
    return {'mean': np.mean(array), 'median': np.median(array), 'mode': st.mode(array).mode}
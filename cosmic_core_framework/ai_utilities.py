# ai_utilities.py - shared AI helper functions
import numpy as np
from typing import Any, Dict

def normalize_signal(x):
    arr = np.asarray(x, dtype=float)
    m = arr.mean() if arr.size else 0.0
    s = arr.std() if arr.size else 1.0
    return (arr - m) / (s or 1.0)

def load_model(path):
    # placeholder loader - actual model loading deferred to specialized modules
    return {'model_path': path}

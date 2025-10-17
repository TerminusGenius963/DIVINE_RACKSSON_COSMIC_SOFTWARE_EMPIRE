# golden_ratio_layouts.py - helper to compute golden ratio-based sizing
PHI = (1 + 5 ** 0.5) / 2.0

def fit_size(total_width):
    return {'main': int(total_width / PHI), 'side': int(total_width - total_width / PHI)}

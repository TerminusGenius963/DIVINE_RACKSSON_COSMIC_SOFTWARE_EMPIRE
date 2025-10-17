# energy_meter.py - simulates an energy score computation
def compute_energy_score(signal_values):
    values = [float(v) for v in signal_values]
    if not values:
        return 0.0
    return sum(values) / len(values)

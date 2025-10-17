def calculate_profit_projection(base_revenue, life_path=8):
    multiplier = 1.0 + (life_path / 100.0)
    return base_revenue * multiplier

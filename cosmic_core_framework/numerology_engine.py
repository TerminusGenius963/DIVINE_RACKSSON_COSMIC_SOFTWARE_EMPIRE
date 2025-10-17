# numerology_engine.py
from datetime import datetime

class DivineNumerology:
    def __init__(self, sacred_numbers=None):
        self.sacred_numbers = sacred_numbers or [1,7,8,11,22,88,888]

    def calculate_life_path(self, birth_date: str) -> int:
        # birth_date expected 'YYYY-MM-DD'
        try:
            dt = datetime.strptime(birth_date, '%Y-%m-%d')
            digits = [int(d) for d in dt.strftime('%Y%m%d')]
            total = sum(digits)
            # reduce to single or master number
            while total > 22 and total not in (11,22):
                total = sum(int(c) for c in str(total))
            return total
        except Exception:
            return 8  # default to Racksson life path if parsing fails

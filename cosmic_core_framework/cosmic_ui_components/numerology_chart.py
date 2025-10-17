# numerology_chart.py - creates a minimal numerology payload for frontends
def generate_chart(life_path:int, destiny:int=None):
    return {
        'life_path': life_path,
        'destiny': destiny or (life_path + 1),
        'interpretation': f'Path {life_path} resonates with abundance.'
    }

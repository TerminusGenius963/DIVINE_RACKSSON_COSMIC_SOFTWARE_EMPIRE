# divine_widgets.py - small widget generators
def badge(name, icon='✨'):
    return {'badge':name, 'icon':icon}

def progress_bar(percent):
    return {'type':'progress', 'value': percent}

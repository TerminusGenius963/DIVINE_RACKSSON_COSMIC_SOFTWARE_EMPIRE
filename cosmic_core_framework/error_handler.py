# error_handler.py - application-wide error helpers
class CosmicError(Exception):
    pass

def handle(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            raise CosmicError(f"Cosmic error in {func.__name__}: {e}")
    return wrapper

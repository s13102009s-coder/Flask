import os
import sys

def get_base_dir():
    """Папка, где лежит EXE (или .py при разработке)."""
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    else:
        return os.path.dirname(os.path.abspath(__file__))

NAME_FILE_SAVES = os.path.join(get_base_dir(), "saves.txt")

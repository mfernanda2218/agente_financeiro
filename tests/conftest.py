import sys
from pathlib import Path

# Garante que a raiz do projeto esteja no path para imports de `src`
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

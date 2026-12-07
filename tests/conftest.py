import sys
from pathlib import Path

# The exercises are scripts in src/, not a package
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))

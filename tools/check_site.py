"""Manually run the nudisco ai der integrity checker from a source checkout."""
import sys
from pathlib import Path
if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from nudisco_ai_der.integrity import main
if __name__ == '__main__':
    raise SystemExit(main())

"""Compatibility entry point for the nudisco ai local source inspector."""
import sys
from pathlib import Path

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from nudisco_ai_der import inspect_site as _implementation

if __name__ == '__main__':
    sys.exit(_implementation.main())
else:
    sys.modules[__name__] = _implementation

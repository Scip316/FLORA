"""Compatibility import; analysis source lives in the topic notebook."""
from notebook_support import load_into

load_into('chemistry_formulas', globals())

if __name__ == "__main__":
    main()

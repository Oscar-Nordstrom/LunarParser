import pandas as pd

def to_float(val):
    if pd.isna(val):
        return 0.0
    s = str(val).strip()
    # Remove dot used as thousands separator, then swap comma → dot
    s = s.replace(".", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        # If something still can’t be parsed, return 0 and you can investigate later
        return 0.0
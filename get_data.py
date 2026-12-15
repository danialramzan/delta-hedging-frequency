"""Download the public input for the real-data sections.

    python get_data.py

Writes data/fred_vixcls.csv: the Cboe VIX index (daily close), FRED series VIXCLS,
https://fred.stlouisfed.org/series/VIXCLS.

The S&P 500 daily closes (data/spx_close.csv, columns: date, close) are NOT downloaded:
the original analysis used closes from LSEG Workspace, which may not be redistributed.
Export them from any data source you have access to (see README).
"""
from pathlib import Path
from urllib.request import urlopen

URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS&cosd=1990-01-01&coed=2025-12-31"
out = Path(__file__).resolve().parent / "data" / "fred_vixcls.csv"
out.parent.mkdir(exist_ok=True)
with urlopen(URL, timeout=60) as resp:
    out.write_bytes(resp.read())
print("wrote", out)

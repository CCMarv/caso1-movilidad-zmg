#!/usr/bin/env python3
"""Export curated tables as CSV inputs for Power BI.

This script converts the curated parquet outputs into flat CSV files and
writes a small manifest that documents the intended import order.
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    curated = root / "data" / "curated"
    out_dir = root / "powerbi" / "inputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    fct = pd.read_parquet(curated / "fct_incidentes.parquet")
    dim_tiempo = pd.read_parquet(curated / "dim_tiempo.parquet")
    dim_zona = pd.read_parquet(curated / "dim_zona.parquet")

    fct.to_csv(out_dir / "fct_incidentes.csv", index=False)
    dim_tiempo.to_csv(out_dir / "dim_tiempo.csv", index=False)
    dim_zona.to_csv(out_dir / "dim_zona.csv", index=False)

    manifest = out_dir / "import_manifest.md"
    manifest.write_text(
        "# Power BI Import Manifest\n\n"
        "1. Load `dim_zona.csv`.\n"
        "2. Load `dim_tiempo.csv`.\n"
        "3. Load `fct_incidentes.csv`.\n"
        "4. Create 1:N relationships from dimensions to facts.\n"
        "5. Add DAX measures from `powerbi/dax_medidas.html` (open in browser, copy each measure with its button).\n",
        encoding="utf-8",
    )

    print("Exported:")
    print(out_dir / "fct_incidentes.csv")
    print(out_dir / "dim_tiempo.csv")
    print(out_dir / "dim_zona.csv")
    print(manifest)


if __name__ == "__main__":
    main()

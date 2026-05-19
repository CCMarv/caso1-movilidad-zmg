"""Data cleaning and materialization pipeline for Caso 1 - Movilidad ZMG.

This module provides functions to load the raw source, normalize column
names, construct a simple fact table and dimensions, and write parquet
files to a curated directory.
"""
from __future__ import annotations
from pathlib import Path
import argparse
import pandas as pd
import numpy as np


BBOX_LAT = (20.50, 20.90)
BBOX_LNG = (-103.55, -103.15)
RETRASO_MIN, RETRASO_MAX = 0, 240
SEVERIDAD_ORDEN = ["Baja", "Media", "Alta"]

# INEGI 2020 — proxy estable de exposicion para tasas normalizadas
POBLACION_ZMG: dict[str, int] = {
    "Centro": 1_385_629,
    "Zapopan": 1_476_491,
    "Tlaquepaque": 687_127,
    "Tonala": 569_913,
    "Tlajomulco": 727_750,
    "El Salto": 230_064,
}


def cargar_crudo(path: Path) -> pd.DataFrame:
    """Read the raw Excel file into a DataFrame.

    The function expects a path to an Excel file. If the file does not
    exist, an empty DataFrame is returned.
    """
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")
    return pd.read_excel(path)


def normalizar_esquema(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize column names to snake_case lower-case.

    This is a conservative implementation: replace spaces and hyphens,
    lower case, and remove parentheses.
    """
    cols = {
        c: (
            c.strip()
            .lower()
            .replace(" ", "_")
            .replace("-", "_")
            .replace("(", "")
            .replace(")", "")
        )
        for c in df.columns
    }
    return df.rename(columns=cols)


def construir_fct_incidentes(df_raw: pd.DataFrame) -> pd.DataFrame:
    """Construct a canonical fact table from the raw DataFrame.

    The function performs type conversions, basic validation and filters
    coordinates outside the bounding box and extreme retraso values.
    """
    df = normalizar_esquema(df_raw.copy())

    # Ensure essential columns exist
    for col in ["id_reporte", "fecha", "hora", "latitud", "longitud", "tiempo_retraso_min"]:
        if col not in df.columns:
            df[col] = pd.NA

    # Parse dates
    if not pd.api.types.is_datetime64_any_dtype(df["fecha"]):
        df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")

    # Normalize numeric retraso
    df["retraso_min"] = pd.to_numeric(df.get("tiempo_retraso_min", df.get("retraso_min")), errors="coerce").fillna(0).clip(lower=RETRASO_MIN, upper=RETRASO_MAX)

    # Hour as integer
    if "hora" in df.columns:
        df["hora"] = pd.to_numeric(df["hora"], errors="coerce").fillna(0).astype(int)
    else:
        df["hora"] = df["fecha"].dt.hour.fillna(0).astype(int)

    # Filter by bounding box where coordinates present
    lat_ok = df["latitud"].between(BBOX_LAT[0], BBOX_LAT[1], inclusive="both") if "latitud" in df.columns else pd.Series(True, index=df.index)
    lng_ok = df["longitud"].between(BBOX_LNG[0], BBOX_LNG[1], inclusive="both") if "longitud" in df.columns else pd.Series(True, index=df.index)
    df_fct = df[lat_ok & lng_ok].copy()

    # Standardize severity
    if "severidad" in df_fct.columns:
        df_fct["severidad"] = pd.Categorical(df_fct["severidad"], categories=SEVERIDAD_ORDEN, ordered=True)

    # Minimal column selection
    cols_keep = [
        c
        for c in [
            "id_reporte",
            "fecha",
            "hora",
            "zona",
            "tipo_incidente",
            "severidad",
            "retraso_min",
            "latitud",
            "longitud",
            "clima",
            "estado",
            "fuente",
        ]
        if c in df_fct.columns
    ]
    return df_fct[cols_keep]


def construir_dim_tiempo(df_fct: pd.DataFrame) -> pd.DataFrame:
    dias = pd.date_range(start=df_fct["fecha"].min().date(), end=df_fct["fecha"].max().date())
    dim = pd.DataFrame({"fecha": dias})
    dim["anio"] = dim["fecha"].dt.year
    dim["mes"] = dim["fecha"].dt.month
    dim["dia"] = dim["fecha"].dt.day
    return dim


def construir_dim_zona(df_fct: pd.DataFrame) -> pd.DataFrame:
    if "zona" in df_fct.columns:
        dim = df_fct[["zona"]].drop_duplicates().reset_index(drop=True)
        dim["id_zona"] = dim.index + 1
        dim["poblacion"] = dim["zona"].map(POBLACION_ZMG).astype("Int64")
        return dim
    return pd.DataFrame(columns=["zona", "id_zona", "poblacion"])


def materializar(df_raw: pd.DataFrame, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    fct = construir_fct_incidentes(df_raw)
    fct.to_parquet(out_dir / "fct_incidentes.parquet", index=False)
    construir_dim_tiempo(fct).to_parquet(out_dir / "dim_tiempo.parquet", index=False)
    construir_dim_zona(fct).to_parquet(out_dir / "dim_zona.parquet", index=False)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", type=Path, required=True, help="Path to raw Excel file")
    p.add_argument("--out", type=Path, required=True, help="Output curated directory")
    args = p.parse_args()

    df_raw = cargar_crudo(args.input)
    materializar(df_raw, args.out)


if __name__ == "__main__":
    main()

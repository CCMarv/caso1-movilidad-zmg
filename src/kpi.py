"""KPI calculation helpers for Caso 1 - Movilidad ZMG.

This module exposes small helper functions that compute and return
pandas DataFrames for export to CSV or use in Power BI.
"""
from __future__ import annotations
import pandas as pd


def kpi_por_zona(fct: pd.DataFrame) -> pd.DataFrame:
    """Aggregated KPIs by zone, ordered by mean retraso descending."""
    if fct.empty:
        return pd.DataFrame()
    out = (
        fct.groupby("zona", observed=True)
        .agg(n_reportes=("id_reporte", "nunique"), retraso_medio=("retraso_min", "mean"))
        .reset_index()
        .sort_values("retraso_medio", ascending=False)
    )
    return out


def kpi_hora_clima(fct: pd.DataFrame) -> pd.DataFrame:
    """Pivot table hour x clima for heatmap generation."""
    if fct.empty:
        return pd.DataFrame()
    mat = (
        fct.groupby(["hora_int", "clima"], observed=True)
        .size()
        .unstack(fill_value=0)
    )
    return mat


def kpi_zona_tipo(fct: pd.DataFrame) -> pd.DataFrame:
    """Zone x type matrix for grouped bar charts."""
    if fct.empty:
        return pd.DataFrame()
    tbl = (
        fct.groupby(["zona", "tipo_incidente"], observed=True)
        .size()
        .reset_index(name="count")
    )
    return tbl

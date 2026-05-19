#!/usr/bin/env python3
"""Build a local geographic layer and static map for Caso 1.

This script creates `data/geo/zmg_municipios.geojson` from incident points
(grouped by `zona`) and exports a static choropleth + points map to
`outputs/figuras_eda/05_mapa_zmg.png`.
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    curated = root / "data" / "curated"
    out_geo = root / "data" / "geo"
    out_fig = root / "outputs" / "figuras_eda"

    out_geo.mkdir(parents=True, exist_ok=True)
    out_fig.mkdir(parents=True, exist_ok=True)

    fct = pd.read_parquet(curated / "fct_incidentes.parquet")

    puntos = gpd.GeoDataFrame(
        fct,
        geometry=gpd.points_from_xy(fct["longitud"], fct["latitud"]),
        crs="EPSG:4326",
    )

    # Build zone polygons as convex hulls from observed incident points.
    zonas = (
        puntos.groupby("zona", observed=True)["geometry"]
        .apply(lambda s: s.union_all().convex_hull if hasattr(s, "union_all") else s.unary_union.convex_hull)
        .reset_index()
    )
    zmg = gpd.GeoDataFrame(zonas, geometry="geometry", crs="EPSG:4326")

    n_por_zona = fct.groupby("zona", observed=True).size().rename("n").reset_index()
    zmg = zmg.merge(n_por_zona, on="zona", how="left")

    zmg.to_file(out_geo / "zmg_municipios.geojson", driver="GeoJSON")

    fig, ax = plt.subplots(figsize=(9, 9))
    zmg.plot(
        column="n",
        cmap="Blues",
        linewidth=0.8,
        edgecolor="white",
        legend=True,
        legend_kwds={"label": "Incidentes por zona", "shrink": 0.6},
        ax=ax,
    )
    puntos.plot(
        ax=ax,
        markersize=(puntos["retraso_min"].clip(lower=5) / 2),
        alpha=0.45,
        color="#b22222",
        edgecolor="white",
        linewidth=0.2,
    )
    ax.set_axis_off()
    ax.set_title("ZMG abril 2026 - Incidentes por zona y puntos de retraso", loc="left")
    fig.tight_layout()
    fig.savefig(out_fig / "05_mapa_zmg.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    print("Geo layer:", out_geo / "zmg_municipios.geojson")
    print("Map figure:", out_fig / "05_mapa_zmg.png")


if __name__ == "__main__":
    main()

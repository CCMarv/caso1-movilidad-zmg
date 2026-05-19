#!/usr/bin/env python3
"""Runner script to execute the wrangling pipeline from `src.clean`.

Usage:
  python scripts/run_wrangling.py --input data/raw/file.xlsx --out data/curated
"""
from pathlib import Path
import argparse
import sys

def run(input_path: str, out_dir: str):
    # Ensure the repository root is importable when running as a script.
    repo_root = Path(__file__).resolve().parents[1]
    if str(repo_root) not in sys.path:
        sys.path.insert(0, str(repo_root))

    # import here to allow running even if package not fully configured
    try:
        from src.clean import cargar_crudo, materializar
    except Exception as e:
        print('Error importing src.clean:', e)
        raise

    df = cargar_crudo(Path(input_path))
    materializar(df, Path(out_dir))


def main(argv=None):
    parser = argparse.ArgumentParser(description='Run wrangling pipeline')
    parser.add_argument('--input', '-i', required=True, help='Input raw file path (Excel)')
    parser.add_argument('--out', '-o', required=True, help='Output directory to write curated parquet files')
    args = parser.parse_args(argv)

    input_path = args.input
    out_dir = args.out

    out_dir_p = Path(out_dir)
    out_dir_p.mkdir(parents=True, exist_ok=True)

    run(input_path, str(out_dir_p))
    print('Wrangling completed. Curated files in', str(out_dir_p))


if __name__ == '__main__':
    main()

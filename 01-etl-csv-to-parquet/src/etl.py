import argparse
import logging
from pathlib import Path
import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)
logger = logging.getLogger("etl")

def clean_df(df: pd.DataFrame, min_year: int) -> pd.DataFrame:
    # Tipagem
    df['id'] = pd.to_numeric(df['id'], errors='coerce').astype('Int64')
    df['title'] = df['title'].astype(str).str.strip()
    df['genre'] = df['genre'].astype(str).str.strip()
    df['year'] = pd.to_numeric(df['year'], errors='coerce').astype('Int64')
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

    # Regras de qualidade
    df = df.dropna(subset=['id', 'title', 'year'])
    df = df[df['year'] >= min_year]
    df = df.drop_duplicates(subset=['id'])

    # Normalizações
    df['title'] = df['title'].str.title()
    df['genre'] = df['genre'].str.title()

    return df

def write_parquet_partitioned(df: pd.DataFrame, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for year, part in df.groupby('year'):
        part_dir = output_dir / f"year={year}"
        part_dir.mkdir(parents=True, exist_ok=True)
        filepath = part_dir / "data.parquet"
        part.drop(columns=['year']).to_parquet(filepath, index=False)

def run(input_dir: Path, output_dir: Path, min_year: int) -> None:
    # concatena todos os CSVs
    all_csv = list(Path(input_dir).glob("*.csv"))
    if not all_csv:
        logger.warning("Nenhum CSV encontrado em %s", input_dir)
        return
    frames = [pd.read_csv(p) for p in all_csv]
    raw = pd.concat(frames, ignore_index=True)

    logger.info("Linhas brutas: %d", len(raw))
    cleaned = clean_df(raw, min_year=min_year)
    logger.info("Linhas após limpeza: %d", len(cleaned))

    write_parquet_partitioned(cleaned, output_dir=output_dir)
    logger.info("Parquet gerado em %s", output_dir)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Mini ETL CSV -> Parquet")
    parser.add_argument("--input", type=str, required=True, help="Pasta com CSVs de entrada")
    parser.add_argument("--output", type=str, required=True, help="Pasta para salvar Parquet particionado")
    parser.add_argument("--min_year", type=int, default=2000, help="Ano mínimo para filtrar")
    args = parser.parse_args()

    run(Path(args.input), Path(args.output), min_year=args.min_year)

# 01 — Mini ETL: CSV → Parquet

Pequeno pipeline local que:
1. Lê CSVs de `data/raw/`
2. Faz limpeza/validação básica
3. Gera `Parquet` em `data/curated/`
4. Mantém **logs estruturados** e **testes** (`pytest`)

## Como rodar

```bash
# dentro de 01-etl-csv-to-parquet
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# run
python src/etl.py --input data/raw --output data/curated --min_year 2000

# tests
pytest -q
```

## Entradas e saídas
- Entrada: CSV com colunas `id,title,genre,year,rating`
- Saída: Parquet particionado por ano em `data/curated/year=YYYY/*.parquet`

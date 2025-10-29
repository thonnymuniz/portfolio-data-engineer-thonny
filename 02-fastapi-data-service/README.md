# 02 — FastAPI Data Service (Parquet → REST)

API simples que lê os arquivos **Parquet** gerados pelo projeto `01-etl-csv-to-parquet` e expõe endpoints REST.

## Como rodar

```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Execute (por padrão lê ../01-etl-csv-to-parquet/data/curated)
uvicorn app.main:app --reload --port 8000
```

### Endpoints

- `GET /health` → status
- `GET /movies` → lista registros
- `GET /movies?year=2019` → filtra por ano
- `GET /movies?min_rating=8.5` → filtra por nota mínima

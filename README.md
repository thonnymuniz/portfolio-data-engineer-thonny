# Portfólio de Engenharia de Dados — Thonny Muniz

Este repositório reúne projetos práticos e **100% executáveis localmente** que demonstram habilidades-chave de um Data Engineer:
- **ETL/ELT** com Python (limpeza, validação, partição) → output em **Parquet**
- **Boas práticas de desenvolvimento**: `argparse`, `logging`, estrutura de pastas, testes com `pytest`
- **APIs de dados** com **FastAPI**
- **CI** com GitHub Actions (lint + testes)

> **Como usar**  
> - Requer: Python 3.10+  
> - Entre em cada pasta de projeto e siga o `README.md`.  
> - Rode localmente; cloud é opcional.  

## Roadmap de Projetos

1. **01-etl-csv-to-parquet** — Mini pipeline local de ingestão de CSV → limpeza → Parquet (com testes).
2. **02-fastapi-data-service** — API para servir dados do `curated/` em endpoints REST (listar/filtrar).

> Próximos (sugestão):  
> 3. **03-airflow-dag** — Orquestração de um job simples (simulado) com dependências / sensors.  
> 4. **04-deltalake-databricks** — Versão Databricks/Delta Lake do projeto 01 (quando desejar portar).  
> 5. **05-batch-to-bi** — ETL → Parquet → Power BI (publicar relatório exemplo).

## Como apresentar no currículo

- **Ação + tecnologia + resultado + métrica**
  - *Ex.:* “Projetei pipeline **Python/Parquet** que tratou **12M linhas/mês**, com **logs estruturados**, **tests** e **CI**, reduzindo tempo de ingestão em **35%**.”

## Estrutura do repo

```
portfolio-data-engineer-thonny/
├─ 01-etl-csv-to-parquet/
├─ 02-fastapi-data-service/
├─ .github/workflows/python-ci.yml
├─ .gitignore
└─ LICENSE
```

---

**Autor:** Thonny Tonzar Muniz  
**Última atualização:** 2025-10-29

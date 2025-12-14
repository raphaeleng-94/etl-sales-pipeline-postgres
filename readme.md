# Projeto de Portfólio ETL

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13+-blue.svg)](https://www.postgresql.org/)

Um pipeline ETL inspirado em produção, construído com Python e PostgreSQL, demonstrando sólidos fundamentos em Engenharia de Dados, Modelagem de Dados e Engenharia Analítica. Este projeto segue uma Arquitetura Medallion (Bronze → Silver → Gold), aplica testes de qualidade de dados inspirados no dbt e realiza transformações dentro do banco de dados.

## 📋 Sumário

- [Visão Geral](#visão-geral)
- [Arquitetura](#arquitetura)
- [Descrição das Camadas](#descrição-das-camadas)
- [Esquema do Banco de Dados](#esquema-do-banco-de-dados)
- [Testes de Qualidade de Dados](#testes-de-qualidade-de-dados)
- [Fluxo de Execução](#fluxo-de-execução)
- [Instalação](#instalação)
- [Uso](#uso)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Por Que Este Projeto Se Destaca](#por-que-este-projeto-se-destaca)
- [Autor](#autor)

## 📌 Visão Geral

O pipeline processa dados CSV através de três camadas: Bronze (ingestão bruta), Silver (modelo dimensional limpo) e Gold (agregações prontas para negócios). Todas as transformações a partir da Silver acontecem em SQL dentro do PostgreSQL.

## 🏗️ Arquitetura

```
Fontes (CSV)
   │
   ▼
BRONZE  →  Ingestão bruta (tabelas PostgreSQL)
   │
   ▼
SILVER  →  Modelo dimensional limpo (Star Schema)
   │
   ▼
GOLD    →  Agregações prontas para negócios
```

## 🧱 Descrição das Camadas

### 🟤 Bronze – Ingestão Bruta

**Propósito:**  
Persistir dados brutos com transformação mínima, preservando estrutura e valores originais.

**Características:**
- 1 tabela por fonte
- Sem joins
- Sem regras de negócio

**Exemplo de tabelas:**
- bronze_customers
- bronze_products
- bronze_orders
- bronze_order_items

### ⚪ Silver – Modelo Analítico (Star Schema)

**Propósito:**  
Limpar dados, aplicar regras de negócio e modelar dados para análises.

**Tabelas:**
- dim_customers
- dim_products
- dim_dates
- fact_orders

Todos os joins, deduplicação e cálculos são executados via SQL.

### 🟡 Gold – Camada de Negócios

**Propósito:**  
Entregar conjuntos de dados prontos para uso em BI e Análises.

**Tabelas:**
- gold_sales_daily
- gold_sales_by_product
- gold_kpis

Esta camada contém apenas agregações, sem dados brutos.

## 🗄️ Esquema do Banco de Dados

```sql
CREATE SCHEMA bronze;
CREATE SCHEMA silver;
CREATE SCHEMA gold;
```

## 🧪 Testes de Qualidade de Dados (estilo dbt)

Os testes de qualidade de dados são executados usando asserções SQL.

### Exemplos de Testes

**Não Nulo:**
```sql
SELECT * FROM silver.dim_customers
WHERE customer_id IS NULL;
```

**Unicidade:**
```sql
SELECT customer_id, COUNT(*)
FROM silver.dim_customers
GROUP BY customer_id
HAVING COUNT(*) > 1;
```

**Integridade Referencial:**
```sql
SELECT f.order_id
FROM silver.fact_orders f
LEFT JOIN silver.dim_customers c
  ON f.dim_customer_key = c.dim_customer_key
WHERE c.dim_customer_key IS NULL;
```

Se qualquer teste retornar linhas → pipeline falha.

### 🟡 Camada Gold – Modelos SQL

**Vendas Diárias:**
```sql
CREATE TABLE gold.gold_sales_daily AS
SELECT
  d.date,
  SUM(f.total_amount) AS total_sales,
  COUNT(DISTINCT f.order_id) AS total_orders
FROM silver.fact_orders f
JOIN silver.dim_dates d
  ON f.dim_date_key = d.dim_date_key
GROUP BY d.date;
```

**Vendas por Produto:**
```sql
CREATE TABLE gold.gold_sales_by_product AS
SELECT
  p.product_name,
  SUM(f.quantity) AS total_quantity,
  SUM(f.total_amount) AS total_revenue
FROM silver.fact_orders f
JOIN silver.dim_products p
  ON f.dim_product_key = p.dim_product_key
GROUP BY p.product_name;
```

**KPIs Executivos:**
```sql
CREATE TABLE gold.gold_kpis AS
SELECT
  SUM(total_amount) AS total_revenue,
  COUNT(DISTINCT order_id) AS total_orders,
  SUM(total_amount) / COUNT(DISTINCT order_id) AS avg_ticket
FROM silver.fact_orders;
```

## ▶️ Fluxo de Execução

Execute o pipeline com:

```bash
python main.py
```

Ordem de execução:
1. Carregar CSVs → Tabelas Bronze
2. Construir modelo Silver (SQL)
3. Executar testes de qualidade de dados (Silver)
4. Construir agregações Gold

## 📦 Instalação

1. Clone o repositório:
   ```bash
   git clone https://github.com/raphaeleng-94/etl-portfolio.git
   cd etl-portfolio
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure o banco de dados PostgreSQL e atualize as configurações de conexão em `db.py`.

## 🚀 Uso

Certifique-se de que seus arquivos CSV estejam no diretório `batches/YYYY-MM-DD/`, então execute:

```bash
python main.py
```

## 📁 Estrutura do Projeto

```
.
├── bronze.py          # Lógica da camada Bronze
├── silver.py          # Transformações da camada Silver
├── gold.py            # Agregações da camada Gold
├── quality.py         # Testes de qualidade de dados
├── db.py              # Utilitários de conexão com banco de dados
├── metrics.py         # Métricas e análises
├── main.py            # Script principal de execução ETL
└── readme.md          # Este arquivo
```

## 🧠 Por Que Este Projeto Se Destaca

✔ Arquitetura Medallion  
✔ Transformações SQL-first  
✔ Testes de qualidade de dados  
✔ Modelagem dimensional  
✔ Saídas prontas para negócios  

## 👨‍💻 Autor

Raphael da Silva Amorim  
Engenheiro de Dados

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - consulte o arquivo [LICENSE](LICENSE) para detalhes.
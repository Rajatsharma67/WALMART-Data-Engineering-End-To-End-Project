<p align="center">
  <img src="assets/logo.svg" alt="Retail data engineering project logo" width="120" />
</p>

<h1 align="center">Walmart Data Engineering</h1>
<p align="center"><strong>End-to-end retail analytics pipeline</strong></p>
<p align="center">From raw retail datasets to dimensional models and business-ready insights.</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/AWS%20S3-232F3E?style=for-the-badge&logo=amazons3&logoColor=white" alt="AWS S3" />
  <img src="https://img.shields.io/badge/Snowflake-29B5E8?style=for-the-badge&logo=snowflake&logoColor=white" alt="Snowflake" />
  <img src="https://img.shields.io/badge/dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white" alt="dbt" />
  <img src="https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=postgresql&logoColor=white" alt="SQL" />
</p>
<p align="center">
  <a href="#overview">Overview</a> · <a href="#architecture">Architecture</a> · <a href="#tech-stack">Tech stack</a> · <a href="#data-model">Data model</a> · <a href="#getting-started">Getting started</a> · <a href="#business-use-cases">Use cases</a>
</p>

---

## Overview

This project explores an end-to-end data engineering workflow inspired by Walmart retail operations. It covers ingestion, cloud staging, SQL transformations, dimensional modeling, and analytical reporting using a medallion-style architecture.

## Architecture

<p align="center">
  <img src="assets/architecture.svg" alt="Architecture from raw retail datasets through Bronze cloud landing, Silver warehouse staging and Gold dbt models to BI and SQL reporting" width="100%" />
</p>

| Layer | Responsibility |
| :--- | :--- |
| **Source** | Collect weekly sales, store information, markdowns and economic indicators. |
| **Bronze** | Land raw datasets in AWS S3 or local storage. |
| **Silver** | Stage warehouse tables, enforce types and handle missing values. |
| **Gold** | Use dbt to build facts, dimensions and analytical marts. |
| **Consumption** | Explore modeled data through SQL and BI reports. |

<details>
<summary>View the pipeline as Mermaid</summary>

```mermaid
flowchart LR
    A["Raw retail datasets"] --> B["Bronze · S3 / local storage"]
    B --> C["Silver · Warehouse staging"]
    C --> D["Gold · dbt dimensional models"]
    D --> E["BI & SQL analytics"]
    classDef source fill:#e4efff,stroke:#3973bf,color:#102c61
    classDef bronze fill:#f3dfd0,stroke:#ad713d,color:#49301c
    classDef silver fill:#e5e9ef,stroke:#72839b,color:#243248
    classDef gold fill:#fff0b8,stroke:#bd8d12,color:#4d3500
    class A,E source
    class B bronze
    class C silver
    class D gold
```

</details>

## Tech stack

| Area | Tools |
| :--- | :--- |
| Language & processing | Python, Pandas, SQLAlchemy |
| Cloud storage | AWS S3 or local storage |
| Warehouse | Snowflake / PostgreSQL |
| Transformation | dbt, SQL |
| Cloud access | Boto3 |
| Orchestration | Python scripts; Airflow optional |
| Analytics | Tableau, Power BI, SQL |

## Data model

The warehouse follows a Kimball-style star schema.

| Model | Purpose |
| :--- | :--- |
| `dim_date` | Calendar attributes and holiday indicators |
| `dim_store` | Store metadata and attributes |
| `fct_weekly_sales` | Weekly sales and associated promotional and economic measures |

Review the grain and aggregation rules before summing non-additive measures such as CPI and fuel prices.

## Repository structure

```text
├── data/                 # Raw or sample CSV files
├── dbt/                  # dbt project
│   ├── models/           # Staging and mart models
│   └── dbt_project.yml    # dbt configuration
├── sql/                  # Setup, loading and validation SQL
├── notebooks/            # Exploratory analysis
├── scripts/              # Python ingestion and ETL
├── assets/               # README visuals
├── .gitignore
└── README.md
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Rajatsharma67/WALMART-Data-Engineering-End-To-End-Project.git
cd WALMART-Data-Engineering-End-To-End-Project
```

### 2. Set up Python

```bash
python -m venv .venv
```

Activate the environment using the command for your platform.

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

Install dependencies if the repository includes a requirements file.

```bash
pip install -r requirements.txt
```

### 3. Configure the environment

Create a local `.env` file and supply the values required by your selected warehouse and storage setup.

```dotenv
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=your_host
DB_PORT=your_port
DB_NAME=your_database
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
```

Keep credentials out of version control. Configure the appropriate dbt profile and adapter for your warehouse before running dbt.

### 4. Run the pipeline

Execute the ingestion scripts for your environment to land and load the raw datasets. Then run the dbt models and tests from the project directory.

```bash
cd dbt
dbt run
dbt test
```

## Business use cases

- **Holiday impact** — Compare weekly sales across holiday and non-holiday periods by store type.
- **Markdown analysis** — Explore relationships between promotional markdowns and sales.
- **Economic context** — Examine sales alongside CPI and fuel prices.

These analyses identify patterns and associations. Establishing causal effects requires additional analysis.

## Contributing

Issues and pull requests are welcome. Share improvements to ingestion, model tests, documentation or analytical use cases through the repository.

---

<p align="center">Walmart-inspired retail analytics · Data engineering portfolio project</p>

🛒 Walmart Data Engineering End-to-End Project

An enterprise-grade, end-to-end Data Engineering pipeline built to ingest, process, model, and analyze retail sales and operational data inspired by Walmart's business scenarios. This project implements modern data stack (MDS) practices, featuring robust data extraction, cloud storage staging, modular SQL transformations, and dimensional data modeling.

🏗️ Architecture & Data Flow

The project follows a standard Medallion / Modern Data Warehouse Architecture:

Plaintext
[ Raw Data Sources / Kaggle ] 
         │
         ▼
    [ AWS S3 / Cloud Storage ] (Bronze Layer / Raw Landing)
         │
         ▼
  [ Snowflake / Database ] (Silver Layer / Staging & Cleaning)
         │
         ▼
     [ dbt (Data Build Tool) ] (Gold Layer / Dimensional Fact & Mart Models)
         │
         ▼
[ BI & Analytics / Tableau / Power BI / SQL Reports ]

Ingestion / Bronze Layer: Raw datasets (sales, store information, markdown data, and macroeconomic factors like CPI and fuel prices) are loaded into cloud storage.

Staging / Silver Layer: Data is loaded into the data warehouse where initial data-type casting, null handling, and schema enforcement occur.

Modeling / Gold Layer: Using dbt, data is transformed into a dimensional model (Star Schema comprising Fact and Dimension tables) ready for consumption.

🚀 Tech Stack

Programming Language: Python (Pandas, SQLAlchemy, Boto3)

Cloud Storage & Services: AWS S3 (or local equivalent depending on setup)

Data Warehouse: Snowflake / PostgreSQL

Transformation & Modeling: dbt (Data Build Tool)

Orchestration: Python Scripts / Airflow (optional/configurable)

📁 Repository Structure

├── data/                 # Raw or sample CSV data files
├── dbt/                  # dbt project directory (models, macros, snapshots, schema.yml)
│   ├── models/           # Staging and Mart transformations (Fact & Dims)
│   └── dbt_project.yml   # dbt configurations
├── sql/                  # Raw SQL scripts for database setup, COPY INTO commands, and validation
├── notebooks/            # Jupyter notebooks for exploratory data analysis (EDA)
├── scripts/              # Python automation scripts for ETL execution
├── .gitignore
└── README.md

📊 Data Modeling (Dimensional Design)

The data warehouse employs a Kimball Dimensional Modeling approach:

dim_date: Date dimension capturing year, quarter, month, day, and holiday indicators.

dim_store: Store metadata tracking store type, department ID, and store dimensions/sizes.

fct_weekly_sales: Core fact table holding numeric and additive metrics such as weekly sales, fuel prices, Consumer Price Index (CPI), and markdown data.

🛠️ Getting Started & Installation

1. Clone the Repository

Bash
git clone https://github.com/Rajatsharma67/WALMART-Data-Engineering-End-To-End-Project.git
cd WALMART-Data-Engineering-End-To-End-Project

2. Set Up Virtual Environment

Bash
python -m venv venv
source venv/bin/activate   # On Windows use: venv\Scripts\activate
pip install -r requirements.txt

3. Configure Environment Variables
Create a .env file in the root directory and add your warehouse / cloud credentials:

Code snippet

DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=your_host
DB_PORT=your_port
DB_NAME=your_database
AWS_ACCESS_KEY_ID=your_aws_key
AWS_SECRET_ACCESS_KEY=your_secret_key

4. Run the Pipeline
Step 1: Execute ingestion scripts to load raw data into your storage/warehouse layer.

Step 2: Run transformations using dbt:

Bash
cd dbt
dbt run
dbt test

📈 Key Insights & Business Use Cases

Holiday Impact Analysis: Evaluating how holiday weeks drastically affect sales volume across different store types.

Markdown Efficiency: Assessing the correlation between promotional markdowns (Markdown 1-5) and spikes in weekly sales.

Macroeconomic Factors: Analyzing how external variables like CPI and fuel price shifts impact consumer spending behavior at retail locations.

🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

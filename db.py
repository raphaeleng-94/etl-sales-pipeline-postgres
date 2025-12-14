from sqlalchemy import create_engine


ENGINE = create_engine(
    "postgresql+psycopg2://postgres:postgres@localhost:5432/etl"
)
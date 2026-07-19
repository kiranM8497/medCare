from sqlalchemy import create_engine, text

DATABASE_URL = "postgresql+psycopg://medcare:medcare123@localhost:5433/medcare"

engine = create_engine(DATABASE_URL)

with engine.connect() as conn:
    result = conn.execute(text("SELECT version();"))
    print(result.scalar())

print("✅ PostgreSQL connection successful!")
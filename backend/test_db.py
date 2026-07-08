from sqlalchemy import text

from app.db.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("✅ Connected to PostgreSQL!")
        print("Result:", result.scalar())

except Exception as e:
    print("❌ Connection Failed")
    print(e)
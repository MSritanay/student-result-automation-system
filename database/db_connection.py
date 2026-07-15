from sqlalchemy import create_engine


DATABASE_URL = "postgresql://postgres:2005@localhost/results_automation"


engine = create_engine(DATABASE_URL)

print("Database connected successfully!")
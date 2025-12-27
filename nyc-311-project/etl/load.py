import pandas as pd
from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:SumitPawar%402039@db.kaxsaxfowtcthllwsfrd.supabase.co:5432/postgres"

engine = create_engine(DATABASE_URL)

df = pd.read_csv("clean_311_data.csv", low_memory=False)

df.to_sql(
    "service_requests",
    engine,
    if_exists="append",
    index=False,
    chunksize=5000
)

print("✅ Data successfully loaded into Supabase")

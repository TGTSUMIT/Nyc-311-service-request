import pandas as pd
import numpy as np

INPUT_FILE = "raw_311_data.csv"
OUTPUT_FILE = "clean_311_data.csv"
CHUNK_SIZE = 100000

first_chunk = True

for chunk in pd.read_csv(INPUT_FILE, chunksize=CHUNK_SIZE, low_memory=False):

    # Parse dates safely
    chunk['created_date'] = pd.to_datetime(chunk['created_date'], errors='coerce')
    chunk['closed_date'] = pd.to_datetime(chunk['closed_date'], errors='coerce')

    # Clean text columns
    chunk['complaint_type'] = (
        chunk['complaint_type']
        .astype(str)
        .str.lower()
        .str.strip()
    )

    chunk['borough'] = chunk['borough'].astype(str).fillna('UNKNOWN')

    # FORCE numeric columns (THIS FIXES YOUR ERROR)
    chunk['latitude'] = pd.to_numeric(chunk['latitude'], errors='coerce')
    chunk['longitude'] = pd.to_numeric(chunk['longitude'], errors='coerce')

    # Zip codes should be text (they are dirty too)
    chunk['incident_zip'] = chunk['incident_zip'].astype(str)

    # Drop duplicates
    chunk = chunk.drop_duplicates()

    # Select only required columns
    chunk = chunk[[
        'complaint_type',
        'descriptor',
        'created_date',
        'closed_date',
        'status',
        'borough',
        'incident_zip',
        'latitude',
        'longitude',
        'agency'
    ]]

    chunk = chunk.rename(columns={'incident_zip': 'zip_code'})

    # Append clean data
    chunk.to_csv(
        OUTPUT_FILE,
        mode='a',
        index=False,
        header=first_chunk
    )

    first_chunk = False

print("✅ Transformation complete (types enforced)")

from pipeline.data_ingestion import load_data
from pipeline.data_cleaning import clean_data
from pipeline.data_storage import store_data
from pipeline.kpi_analysis import calculate_kpis

print("Starting Data Analytics Pipeline...")

df = load_data()
df = clean_data(df)
store_data(df)
calculate_kpis()

print("Pipeline completed successfully")
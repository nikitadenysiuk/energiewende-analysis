import pandas as pd
from sqlalchemy import create_engine
import getpass
 
# 1. Load the data directly from the OPSD source
URL = "https://raw.githubusercontent.com/jenfly/opsd/master/opsd_germany_daily.csv"
df = pd.read_csv(URL)
 
# 2. Explore the data
print(df.head())
print("Shape:", df.shape)
df.info()
print("Missing values per column:")
print(df.isnull().sum())
 
# 3. Clean: convert the date column and derive the year
df["Date"] = pd.to_datetime(df["Date"])
df["Year"] = df["Date"].dt.year
 
# 4. Quick check in pandas — renewable share of consumption by year.
#    Wind/solar data is complete only from 2012, so we focus on 2012+.
yearly = df.groupby("Year")[["Consumption", "Wind", "Solar", "Wind+Solar"]].sum()
yearly = yearly.loc[2012:].copy()
yearly["RES_share_%"] = yearly["Wind+Solar"] / yearly["Consumption"] * 100
print(yearly)
 
# 5. Load the cleaned data into PostgreSQL.
#    Columns are renamed to lowercase, no special characters, for easy SQL.
df_sql = df.rename(columns={
    "Date": "date",
    "Consumption": "consumption",
    "Wind": "wind",
    "Solar": "solar",
    "Wind+Solar": "wind_solar",
    "Year": "year",
})
 
password = getpass.getpass("PostgreSQL password: ")
engine = create_engine(
    f"postgresql+psycopg2://postgres:{password}@localhost:5432/postgres"
)
df_sql.to_sql("energy", engine, if_exists="replace", index=False)
print(f"Loaded {len(df_sql)} rows into PostgreSQL table 'energy'.")
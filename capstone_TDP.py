"""
ISM2411 Capstone — [it_helpdesk.csv] Analysis
Author: Tommy DeLeon Perez
Date:   n/a

Business Questions:
  1. Which month had the highest revenue?
  2. What was the average satisfaction rating for each channel?
  3. What category had the highest average priority?

AI Disclosure: 
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ── 1. LOAD ───────────────────────────────────────────────────
df = pd.read_csv("data/capstone_it_helpdesk.csv")
print(df.shape)
print(df.head())
print(df.tail())
df.info()
print(df.isnull().sum())
print(df.describe())
print("No. of duplicated rows: ", df.duplicated().sum())

# ── 2. CLEAN ──────────────────────────────────────────────────
df.columns = df.columns.str.lower().str.replace(" ", "_") # standardize the column names
df = df.drop_duplicates() # drop duplicate rows
df = df[df["resolution_hours"] != 9999] # drop rows with resolution_hours = 9999 since they are placeholder values
df["satisfaction"] = df["satisfaction"].fillna(df.groupby("channel")["satisfaction"].transform("mean")) # fill missing satisfaction values with the mean satisfaction for that channel
df["opened_date"] = pd.to_datetime(df["opened_date"], errors="coerce") # convert the opened_date column to datetime
df = df.dropna(subset=["opened_date"]) # drop rows with missing opened_date since you can't compute monthly revenue without it
df = df.dropna(subset=["channel"]) # drop rows with missing channel since you can't compute satisfaction by channel without it
df["billed_amount"] = df["billed_amount"].str.replace("$", "", regex=False) # remove the dollar sign from the billed_amount column
df["billed_amount"] = df["billed_amount"].str.replace(",", "", regex=False).astype(float) # convert the billed_amount column to float
df.info()
print("Clean shape:", df.shape)

# ── 3. DERIVED COLUMNS ────────────────────────────────────────

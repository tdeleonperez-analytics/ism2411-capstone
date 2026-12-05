"""
ISM2411 Capstone — [it_helpdesk.csv] Analysis
Author: Tommy DeLeon Perez
Date:   n/a

Business Questions:
  1. Which month had the highest revenue?
  2. What was the average satisfaction rating for each channel?
  3. Which ticket types take the longest?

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
df["category"] = df["category"].str.lower().str.strip() # remove leading and trailing whitespace from the category column
df["category"] = df["category"].replace(
    {
        "hard ware" : "hardware",
        "netwrok" : "network",
    }
)
df.info()
print("Clean shape:", df.shape)

# ── 3. DERIVED COLUMNS ────────────────────────────────────────
df["month"] = df["opened_date"].dt.month
print(df.head())

# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────
print("\nDescriptive stats (clean):")
print(df.describe())

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# 1) Which month had the highest revenue?
monthly_revenue = df.groupby("month")["billed_amount"].sum()
fig, ax = plt.subplots(figsize=(10, 6))
plt.bar(monthly_revenue.index, monthly_revenue.values, color="skyblue")
plt.title("Monthly Revenue", fontsize=16)
plt.xlabel("Month", fontsize=14)
plt.ylabel("Revenue ($)", fontsize=14)
plt.tight_layout()
plt.savefig("charts/monthly_revenue.png")
plt.show()
# September has the highest revenue out of all the months.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# 2) What was the average satisfaction rating for each channel?
avg_satisfaction = df.groupby("channel")["satisfaction"].mean()
fig, ax = plt.subplots(figsize=(8, 5))
plt.bar(avg_satisfaction.index, avg_satisfaction.values, color="lightgreen")
plt.title("Average Satisfaction Rating by Channel", fontsize=14)
plt.xlabel("Channel", fontsize=12)
plt.ylabel("Average Satisfaction Rating", fontsize=12)
plt.tight_layout()
plt.savefig("charts/avg_satisfaction_by_channel.png")
plt.show()

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# 3) Which ticket types take the longest
avg_resolution_time = df.groupby("category")["resolution_hours"].mean()
fig, ax = plt.subplots(figsize=(10, 6))
plt.bar(avg_resolution_time.index, avg_resolution_time.values, color="salmon")
plt.title("Average Resolution Time by Ticket Type", fontsize=14)
plt.xlabel("Ticket Type", fontsize=11)
plt.ylabel("Average Resolution Time (hours)", fontsize=11)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/avg_resolution_time_by_ticket_type.png")
plt.show()

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")
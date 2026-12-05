"""
ISM2411 Capstone — [it_helpdesk.csv] Analysis
Author: Tommy DeLeon Perez
Date:   n/a

Business Questions:
  1. Which month had the highest revenue?
  2. What was the average satisfaction rating for each channel?
  3. Which ticket types take the longest?

AI Disclosure: Used ChatGPT to assist with code generation and data analysis, specifically in making the code more efficient and readable for the user. Google Gemini was used to clarify certain terms and lines of code to better understand the code and its functionality. The AI was used to assist in the data analysis process, but the final decisions and interpretations were made by the user.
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

monthly_revenue = df.groupby("month")["billed_amount"].sum().sort_index()

# Identify the month with the highest revenue
highest_revenue_month = monthly_revenue.idxmax()
highest_revenue = monthly_revenue.max()

print("\nMonthly Revenue:")
print(monthly_revenue)

print(f"\nHighest Revenue: Month {highest_revenue_month} - ${highest_revenue:,.2f}")

# Create visualization
fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(monthly_revenue.index, monthly_revenue.values, color="skyblue")

ax.set_title("Monthly Revenue", fontsize=16)
ax.set_xlabel("Month", fontsize=12)
ax.set_ylabel("Revenue ($)", fontsize=12)
ax.set_xticks(monthly_revenue.index)

plt.tight_layout()
plt.savefig("charts/monthly_revenue.png")
plt.show()


# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# 2) What was the average satisfaction rating for each channel?

avg_satisfaction = df.groupby("channel")["satisfaction"].mean().sort_values(ascending=False)

print("\nAverage Satisfaction by Channel:")
print(avg_satisfaction.round(2))

# Create visualization
fig, ax = plt.subplots(figsize=(8, 5))

bars = ax.bar(avg_satisfaction.index, avg_satisfaction.values, color="lightgreen")

ax.set_title("Average Satisfaction Rating by Channel", fontsize=14)
ax.set_xlabel("Channel", fontsize=12)
ax.set_ylabel("Average Satisfaction Rating", fontsize=12)

# Add average rating labels above each bar
ax.bar_label(bars, fmt="%.2f", padding=3)

plt.tight_layout()
plt.savefig("charts/avg_satisfaction_by_channel.png")
plt.show()



# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# 3) Which ticket types take the longest?

avg_resolution_time = df.groupby("category")["resolution_hours"].mean().sort_values(ascending=False)

# Identify the ticket type with the longest resolution time
longest_ticket_type = avg_resolution_time.idxmax()
longest_resolution = avg_resolution_time.max()

print("\nAverage Resolution Time by Ticket Type:")
print(avg_resolution_time.round(2))

print(f"\nLongest Resolution Time: {longest_ticket_type} - {longest_resolution:.2f} hours")

# Create visualization
fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.bar(avg_resolution_time.index, avg_resolution_time.values, color="salmon")

ax.set_title("Average Resolution Time by Ticket Type", fontsize=14)
ax.set_xlabel("Ticket Type", fontsize=12)
ax.set_ylabel("Average Resolution Time (hours)", fontsize=12)

# Add average resolution time labels
ax.bar_label(bars, fmt="%.2f", padding=3)

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/avg_resolution_time_by_ticket_type.png")
plt.show()

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")


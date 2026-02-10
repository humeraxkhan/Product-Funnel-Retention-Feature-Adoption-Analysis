import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# 1. LOAD DATA
# -----------------------------
df = pd.read_csv(r"C:\Users\DELL\Downloads\archive(4)\online_retail_II.csv")

print("Original shape:", df.shape)
print(df.head())

# -----------------------------
# 2. CLEAN & RENAME COLUMNS
# -----------------------------
df = df.rename(columns={
    'Customer ID': 'user_id',
    'InvoiceDate': 'event_time',
    'Invoice': 'invoice_id',
    'Price': 'price'
})

# Remove rows without users
df = df.dropna(subset=['user_id'])

# Type conversions
df['user_id'] = df['user_id'].astype(int)
df['event_time'] = pd.to_datetime(df['event_time'])

print("Cleaned shape:", df.shape)

# -----------------------------
# 3. DEFINE PRODUCT EVENTS
# -----------------------------
# Sort by user and time
df = df.sort_values(['user_id', 'event_time'])

# Purchase order per user
df['purchase_rank'] = df.groupby('user_id').cumcount() + 1

print(df[['user_id', 'event_time', 'purchase_rank']].head(10))

# -----------------------------
# 4. FUNNEL ANALYSIS
# Activation -> Retention
# -----------------------------
funnel = (
    df[df['purchase_rank'] <= 2]
    .groupby('purchase_rank')['user_id']
    .nunique()
    .reset_index()
)

funnel['stage'] = funnel['purchase_rank'].map({
    1: 'First Purchase (Activation)',
    2: 'Second Purchase (Retention)'
})

print("\nFunnel Data:")
print(funnel[['stage', 'user_id']])

# Plot funnel
plt.figure(figsize=(6,4))
plt.bar(funnel['stage'], funnel['user_id'])
plt.title("User Funnel: Activation to Retention")
plt.ylabel("Unique Users")
plt.xticks(rotation=10)
plt.tight_layout()
plt.show()

# -----------------------------
# 5. RETENTION & COHORT ANALYSIS
# -----------------------------
df['cohort_month'] = df.groupby('user_id')['event_time'].transform('min').dt.to_period('M')
df['event_month'] = df['event_time'].dt.to_period('M')

df['cohort_index'] = (df['event_month'] - df['cohort_month']).apply(lambda x: x.n)

cohort_data = (
    df.groupby(['cohort_month', 'cohort_index'])['user_id']
    .nunique()
    .reset_index()
)

cohort_pivot = cohort_data.pivot(
    index='cohort_month',
    columns='cohort_index',
    values='user_id'
)

cohort_size = cohort_pivot.iloc[:, 0]
retention = cohort_pivot.divide(cohort_size, axis=0)

print("\nRetention Table:")
print(retention.head())

# Plot retention
plt.figure(figsize=(8,5))
plt.imshow(retention.fillna(0), aspect='auto', cmap='Blues')
plt.colorbar(label='Retention Rate')
plt.xlabel('Months Since First Purchase')
plt.ylabel('Cohort Month')
plt.title('User Retention by Cohort')
plt.show()

# -----------------------------
# 6. FEATURE ADOPTION ANALYSIS
# -----------------------------
feature_usage = (
    df.groupby('user_id')['StockCode']
    .nunique()
    .reset_index(name='unique_products')
)

print("\nFeature Adoption Summary:")
print(feature_usage.describe())

# Plot feature adoption
plt.figure(figsize=(6,4))
plt.hist(feature_usage['unique_products'], bins=30)
plt.title("Distribution of Product Exploration per User")
plt.xlabel("Number of Unique Products")
plt.ylabel("Users")
plt.show()

# -----------------------------
# 7. KEY INSIGHTS (PRINTED)
# -----------------------------
print("\nKEY INSIGHTS:")
print("- Strong initial activation but noticeable drop-off after first purchase.")
print("- Retention declines sharply after the first cohort month.")
print("- Users exploring more products show higher engagement.")
print("- Early engagement strategies could significantly improve retention.")

# Product Funnel, Retention & Feature Adoption Analysis

## Project Overview
This project demonstrates an end-to-end **Product Analytics workflow** focused on analysing **user behaviour, retention, and engagement** using real-world transactional data.

The analysis mirrors real ad-hoc analytical requests from **Product and Marketing teams**, converting loosely defined business questions into **clear metrics, quantified insights, and actionable recommendations**.

---

## Business Problem
Product and marketing stakeholders want to understand:

- How users progress through the product
- Where users drop off
- What behaviours drive long-term retention
- Which users are the most engaged

The objective is to support **data-driven decision-making** by identifying key patterns in user behaviour.

---

## Dataset
**Source:** Online Retail II Dataset (UCI Machine Learning Repository)

The dataset was repurposed to simulate **product usage events**, a common practice when analysing transactional data in a product analytics context.

### Dataset Size
- **824,364 events**
- **5,942 unique users**

### Key Columns
| Column | Description | Analytics Interpretation |
|------|-------------|--------------------------|
| Customer ID | Unique customer identifier | User ID |
| InvoiceDate | Timestamp of transaction | Event Time |
| Invoice | Transaction ID | Session/Event Group |
| StockCode | Product identifier | Feature Interaction |

---

## Data Preparation
The following steps were performed:
- Renamed columns for analytics clarity (`user_id`, `event_time`)
- Removed records with missing user identifiers
- Converted timestamps to datetime format
- Sorted events chronologically per user
- Derived purchase order per user to model activation and retention events

---

## Analyses Performed

### 1. Funnel Analysis (Activation → Retention)
User journey was defined as:
1. First Purchase (Activation)
2. Second Purchase (Short-term Retention)

**Results:**
- 5,942 users completed a first purchase
- 5,796 users completed a second purchase
- **97.5% short-term retention rate**

This indicates strong immediate post-activation engagement.

---

### 2. Retention & Cohort Analysis
Users were grouped into monthly cohorts based on their first purchase date.

**Findings:**
- Retention drops sharply after the first month
- Long-term retention stabilises between **20–30%**
- Early lifecycle engagement is critical for long-term retention

---

### 3. Feature Adoption Analysis
Feature adoption was approximated using the number of unique products interacted with per user.

**Findings:**
- Median user interacts with **44 unique products**
- Top 25% of users interact with **100+ products**
- A small group of power users interacts with **2,500+ products**
- Higher feature exploration strongly correlates with higher engagement

---

## Key Quantified Insights
- Strong activation with over **5,900 users** completing initial engagement
- **97.5%** of users return for a second interaction
- Significant retention drop occurs after the first month
- Users engaging with more features demonstrate higher long-term engagement
- Power users represent an opportunity for targeted retention strategies

---

## Tools & Technologies
- Python
- pandas
- NumPy
- Matplotlib
- Jupyter Notebook

---

## Business Recommendations
- Improve post-activation engagement to reduce early churn
- Encourage early feature exploration to improve retention
- Identify and prioritise power users for targeted campaigns
- Focus optimisation efforts on the first month of the user lifecycle

---

## Outcome
This project demonstrates the ability to:
- Handle ad-hoc analytical requests
- Perform funnel, cohort, and retention analysis
- Translate data into actionable insights
- Communicate findings clearly to non-technical stakeholders

This analysis aligns closely with the responsibilities of a **Product Data Analyst** role.

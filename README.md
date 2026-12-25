<div align="center">

# 📊 Data Visualization
### Orphan & Platform Users Data Analysis

**From Raw Data to Meaningful Insights**

A data integration, cleaning, and visualization project using Python, Pandas, and Power BI.

<br>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![CSV](https://img.shields.io/badge/CSV-Data%20Files-2E8B57?style=for-the-badge)

</div>

---

## 📌 Project Overview

**Data Visualization** is a data analysis and integration project focused on orphan records and platform users, including donors, employees, and volunteers.

The project processes two separate datasets, cleans and standardizes their values using **Python and Pandas**, integrates them through a relational key, and presents analytical insights through an interactive **Power BI dashboard**.

The main goal is to transform raw datasets into structured information that helps explore orphan demographics, adoption status, user roles, and geographic distribution.

### 🎯 Project Objectives

- 🧹 Clean and standardize raw datasets.
- 🔗 Integrate orphan and user information.
- 📊 Analyze adoption status and orphan demographics.
- 👥 Explore platform users and their roles.
- 📍 Examine geographic and demographic distributions.
- 📈 Present insights through Power BI visualizations.

---

## 🛠️ Technologies & Tools

| Technology | Purpose |
|---|---|
| 🐍 Python | Data processing and cleaning |
| 🐼 Pandas | Data manipulation and integration |
| 📄 CSV | Raw and processed datasets |
| 📊 Power BI | Data visualization and reporting |
| 📁 PBIX | Power BI report file format |

---

## 📂 Project Structure

```text
data-visualization/
│
├── orphan_data.csv
│
├── user_data.csv
│
├── integration&dataclean.py
│
├── integrated_data.csv
│
├── dataAna.pbix
│
└── README.md
```

| File | Description |
|---|---|
| `orphan_data.csv` | Raw orphan dataset |
| `user_data.csv` | Raw platform users dataset |
| `integration&dataclean.py` | Python script for cleaning and integrating datasets |
| `integrated_data.csv` | Combined and processed dataset |
| `dataAna.pbix` | Power BI analytical report |
| `README.md` | Project documentation |

---

## 📊 Dataset Description

The project uses two primary datasets containing information about orphans and platform users.

### 1. 👧 Orphan Dataset

**File:** `orphan_data.csv`

Contains **10,200 records** and **9 columns** describing orphan information.

| Column | Description |
|---|---|
| Orphan ID | Unique orphan identifier |
| Name | Orphan name |
| Age | Orphan age |
| Gender | Gender |
| City | City |
| Admission Date | Date of admission |
| Health Status | Health condition |
| Adoption Status | Adoption status |
| Sponsor ID | Related sponsor identifier |

**Adoption Distribution:**

| Status | Records |
|---|---:|
| Adopted | 5,064 |
| Not Adopted | 5,136 |
| **Total** | **10,200** |

**Health Status Values:**
- Healthy
- Sick
- Recovering
- Missing values

**Admission Date Range:**

`May 1, 2020 – May 1, 2026`

### 2. 👥 User Dataset

**File:** `user_data.csv`

Contains **10,200 records** and **10 columns** describing platform users.

| Column | Description |
|---|---|
| User ID | User identifier |
| Full Name | User's full name |
| Email | Email address |
| Phone | Phone number |
| Password | Password field in the raw dataset |
| Gender | User gender |
| Date of Birth | Birth date |
| City | City |
| Registration Date | Registration date |
| Role | Platform role |

**User Roles:**

- 👨‍💼 Employee
- 💝 Donor
- 🤝 Volunteer

**Registration Date Range:**

`January 1, 2020 – May 1, 2025`

---

## 🔄 Data Cleaning & Integration

The project uses Python and Pandas to prepare the datasets before visualizing them.

The processing script is:

`integration&dataclean.py`

### 🧹 1. Data Cleaning

**Column Standardization**

- Removes unnecessary spaces from column names.
- Converts column names to lowercase.
- Replaces spaces with underscores.

**Gender Standardization**

- Converts gender values into lowercase.
- Standardizes recognized values into `female` and `male`.
- Replaces other or invalid values with `unknown`.

**Orphan Data Cleaning**

- Converts age values into integers.
- Replaces missing or invalid ages with `0`.
- Converts admission dates into date values.
- Fills missing admission dates using the most frequent date.
- Fills missing health status values with `healthy`.
- Converts health status values to lowercase.

**User Data Cleaning**

- Fills missing email values with `unknown`.
- Fills missing password values with `unknown`.
- Standardizes gender values.
- Converts date of birth and registration date into date values.

### 🔗 2. Data Integration

After cleaning, the two datasets are combined using a **Left Join**.

**Join Condition:**

`orphan_data.sponsor_id = user_data.user_id`

The orphan dataset is the left table, while the user dataset is the right table.

This preserves orphan records while attaching matching user information.

### ⚙️ Data Processing Workflow

```mermaid
flowchart TD
    A[Orphan Dataset] --> C[Python & Pandas]
    B[User Dataset] --> C

    C --> D[Column Standardization]
    D --> E[Data Cleaning]
    E --> F[Date & Value Transformation]
    F --> G[Left Join]
    G --> H[Integrated Dataset]
    H --> I[Power BI Dashboard]
    I --> J[Data Insights]
```

---

## 📈 Integrated Dataset

**Output File:** `integrated_data.csv`

The integration process produces a dataset containing:

| Metric | Value |
|---|---:|
| Original Orphan Records | 10,200 |
| Original User Records | 10,200 |
| Integrated Records | 10,600 |
| Integrated Columns | 19 |

### 📋 Important Integration Details

The integrated dataset contains **10,600 rows instead of 10,200**.

This increase is caused by **200 duplicate User IDs** in the user dataset.

Although all 10,000 distinct sponsor IDs have matching user IDs, some IDs appear more than once in the user dataset.

As a result, the Left Join creates additional rows for those matching records.

The integrated dataset also keeps overlapping fields separately to distinguish between orphan and user information:

| Column | Description |
|---|---|
| `gender_orphan` | Orphan gender |
| `gender_user` | User gender |
| `city_orphan` | Orphan city |
| `city_user` | User city |

> ⚠️ **Data Quality Consideration**
>
> The duplicate User IDs may cause some orphan and user counts to be higher than their actual distinct counts in Power BI.
>
> Analytical measures should account for this issue by using distinct identifiers where appropriate, such as distinct orphan IDs and user IDs.

---

## 📊 Power BI Dashboard

**Report File:** `dataAna.pbix`

The Power BI report contains one page with six visualizations.

### 📉 Dashboard Visualizations

| # | Visualization | Analytical Purpose |
|---|---|---|
| 01 | 📊 Orphans by Gender & Health Status | Compares orphan counts across gender and health conditions |
| 02 | 🥧 Adoption Status | Shows Adopted vs. Not Adopted distribution |
| 03 | 👥 Users by Role | Compares the number of users across platform roles |
| 04 | 📈 Admission Timeline | Displays trends based on orphan admission dates |
| 05 | 🏙️ Orphans by City & Gender | Explores geographic distribution by gender |
| 06 | ⚖️ User Gender by Role | Compares user gender distribution across roles |

### 🔍 Dashboard Insights & Considerations

**1. Adoption Analysis**

The dataset contains a relatively balanced distribution between adopted and not-adopted records.

**2. User Role Analysis**

The dashboard explores the distribution of platform users across Employee, Donor, and Volunteer roles.

**3. Admission Timeline**

The timeline uses `user_id` as its counting field instead of `orphan_id`.

This should be considered when interpreting the visual because the metric may not represent the actual number of admitted orphans.

**4. Geographic Distribution**

The orphan dataset contains **7,677 distinct city values**.

Displaying so many categories in one chart may make the visualization crowded and difficult to interpret.

**5. Duplicate Records**

Because the integrated dataset contains additional rows caused by duplicate user identifiers, some visualizations may overcount records depending on the field and aggregation method used.

---

## 🚀 Getting Started

### 📋 Prerequisites

Make sure you have the following tools installed:

- Python 3
- Pandas
- Power BI Desktop

### 1. Clone the Repository

```bash
git clone https://github.com/esraahamada260/data-visualization.git
```

### 2. Navigate to the Project Directory

```bash
cd data-visualization
```

### 3. Install Dependencies

```bash
pip install pandas
```

### 4. Run the Data Processing Script

Make sure both CSV files are available in the project directory.

```bash
python "integration&dataclean.py"
```

The script processes the datasets and generates:

`integrated_data.csv`

### 5. Open the Power BI Report

Open `dataAna.pbix` using **Power BI Desktop** to explore the available visualizations.

---

## ⚠️ Project Limitations & Future Improvements

The current repository focuses on data preparation, integration, and visualization. It is not a complete orphan management or adoption platform.

| Area | Current Limitation | Suggested Improvement |
|---|---|---|
| 🔗 Data Integration | Duplicate User IDs create additional rows | Validate uniqueness before joining |
| 📊 Data Analysis | Some visuals may count duplicated records | Use distinct-count measures |
| 📈 Timeline | Uses `user_id` instead of `orphan_id` | Use the appropriate orphan identifier |
| 🏙️ Geographic Analysis | Too many city categories | Group cities or display Top N |
| 🔐 Data Security | Password field is retained in the integrated output | Exclude passwords before analysis and sharing |
| 🧪 Testing | No automated tests | Add data validation and integration tests |
| 📖 Documentation | No original execution guide | Document the processing workflow and assumptions |

### 🔐 Data Privacy & Security

The raw user dataset contains a password column, and the current integration process carries this field into the resulting dataset.

**Passwords must not be included in analytical datasets shared with others or embedded in Power BI reports.**

Before sharing the integrated CSV or Power BI report:

- Exclude the `password` column.
- Avoid exposing personal information unnecessarily.
- Use anonymized or aggregated data when possible.
- Review report fields to ensure sensitive information is not included.

> This project is intended for educational data analysis and visualization purposes. It should not be treated as a production-ready data management system.

---

## 🔮 Future Enhancements

Potential improvements include:

- 🧹 Implement stronger data validation and duplicate handling.
- 🔗 Ensure reliable relationships between orphan and user records.
- 📊 Add more meaningful KPIs and analytical measures.
- 📈 Improve dashboard layout and visual readability.
- 🏙️ Introduce geographic grouping and Top N city analysis.
- 🔐 Remove sensitive fields from all analytical outputs.
- 🧪 Add automated checks for data quality and integration accuracy.
- 📖 Expand documentation with dashboard screenshots and detailed findings.

---

## 👩‍💻 Author

**Esraa Hamada Abdel-Badia Mohamed**

Junior Full-Stack .NET Developer | Data Analysis Enthusiast

[GitHub](https://github.com/esraahamada260)  
[LinkedIn](https://www.linkedin.com/in/esraa-hamada-3494b6245/)

---

<div align="center">

### ✨ Turning Raw Data into Meaningful Insights

**Data Visualization | Python • Pandas • Power BI**

</div>

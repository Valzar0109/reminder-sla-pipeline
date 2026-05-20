# 📌 Operational SLA Reminder Automation Pipeline

Python automation pipeline that transforms raw operational data into a clean reminder queue, calculates SLA delays, classifies workflow stages, assigns task owners, and exports a formatted Excel report.

> All data, names, and business entities in this repository are fictional/anonymized for portfolio purposes.

---

## 🚀 Business Problem

Manual back-office reminder tracking can be time-consuming and error-prone when teams need to:

- Clean raw Excel exports
- Standardize inconsistent date formats
- Apply business filters
- Track reminder stages
- Calculate delay metrics
- Assign cases across team members
- Export a clean operational queue

This project automates that workflow using Python.

---

## ✅ Key Features

- Reads operational Excel files
- Normalizes column names
- Converts mixed date formats, including Excel serial dates
- Applies business filters
- Calculates delay between reminder stages
- Classifies the latest workflow stage
- Applies allowed delay thresholds
- Removes completed cases
- Assigns task owners using workload rules
- Exports a formatted Excel table

---

## 🛠️ Tech Stack

- Python
- pandas
- NumPy
- openpyxl
- Excel

---

## 📂 Project Structure

```text
reminder-sla-pipeline/
│
├── data/
│   └── sample_input.xlsx
│
├── output/
│   └── processed_reminder_queue.xlsx
│
├── src/
│   ├── config.py
│   ├── date_utils.py
│   ├── export_utils.py
│   ├── main.py
│   ├── owner_assignment.py
│   ├── reminder_logic.py
│   └── transformations.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the pipeline:

```bash
python src/main.py
```

The processed file will be generated in:

```text
output/processed_reminder_queue.xlsx
```

---

## 🧠 Workflow Logic

```text
Raw Excel File
      ↓
Column Name Normalization
      ↓
Date Conversion
      ↓
Business Filters
      ↓
Reminder Stage Delay Calculation
      ↓
Workflow Stage Classification
      ↓
Allowed Delay Adjustment
      ↓
Completed Case Removal
      ↓
Task Owner Assignment
      ↓
Formatted Excel Export
```

---

## 📊 Example Output Columns

- POLICY_ID
- CONTRACT_ID
- POLICY_HOLDER_NAME
- DUE_DATE
- REMINDER_1
- REMINDER_2
- REMINDER_3
- FINAL_STAGE_DATE
- DAYS_LATE
- CATEGORY_REMINDER
- STATUS
- TASK_OWNER
- ASSIGNED_TO

---

## 🔐 Disclaimer

This repository is a portfolio-safe version of an operational automation workflow.  
It uses fictional data and anonymized business logic. No confidential company, client, or production data is included.

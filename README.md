# NYC Budget Data Automation Tool
**An ETL Pipeline for Municipal Financial Analysis**

## 📌 Project Overview
This project was developed to solve a common challenge in municipal finance: extracting actionable data from large, unstructured PDF reports. Specifically, this tool automates the extraction of key financial figures from the **NYC February 2026 Preliminary Budget**.

## 🚀 Features
- **Automated Text Extraction:** Uses `pdfplumber` to parse multi-page government PDFs.
- **Custom Regex Logic:** Employs advanced Regular Expressions to bypass "leader dots" and accounting notations unique to NYC OMB documents.
- **Data Structuring:** Transforms unstructured report text into a clean CSV format for immediate analysis in Excel or SQL.

## 🛠️ Technical Stack
- **Language:** Python 3.x
- **Libraries:** `pdfplumber` (Extraction), `pandas` (Data Structuring), `re` (Pattern Matching)

## 📊 Sample Output
The tool successfully processed the **FY27 Preliminary Budget**, isolating the following metrics:
- **Total Revenue:** $115,907,309,727
- **Total Expenses:** $115,907,309,727
- **Contract Budget:** Identified and extracted as a structured data point.

## 👥 Collaboration
Co-developed with **Suba Islam**. 
- **Sadiva:** Lead Developer (Backend Logic & Regex Architecture).
- **Suba Islam:** Data Validation & QA (Accuracy testing against OMB original documents).
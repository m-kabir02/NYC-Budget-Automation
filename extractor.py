import pdfplumber
import pandas as pd
import os
import re

# --- CONFIGURATION ---
SOURCE_DIR = './invoices'  # Folder where the PDFs are
OUTPUT_FILE = 'extracted_data.csv'

def extract_pdf_data(file_path):
    data = {
        "File Name": os.path.basename(file_path),
        "Total Revenue": None,
        "Total Expenses": None,
        "Contract Budget": None,
        "Status": "Deep Scan Complete"
    }

    with pdfplumber.open(file_path) as pdf:
        full_text = ""
        for page in pdf.pages[:10]: # Scan first 10 pages for broader data
            full_text += page.extract_text() + "\n"
        
        lines = full_text.split('\n')
        for line in lines:
            # 1. Capture Total Revenue
            if "Total Revenue" in line:
                nums = re.findall(r'[\d,]+', line)
                if nums: data["Total Revenue"] = max(nums, key=len)
            
            # 2. Capture Total Expenses
            if "Total Expense Budget" in line:
                nums = re.findall(r'[\d,]+', line)
                if nums: data["Total Expenses"] = max(nums, key=len)
                
            # 3. Capture Contract Budget
            if "Contract Budget" in line:
                nums = re.findall(r'[\d,]+', line)
                if nums: data["Contract Budget"] = max(nums, key=len)

    return data

def main():
    if not os.path.exists(SOURCE_DIR):
        print(f"Error: Folder '{SOURCE_DIR}' not found. Please create it and add PDFs.")
        return

    all_data = []
    
    print("Starting extraction...")
    for filename in os.listdir(SOURCE_DIR):
        if filename.endswith(".pdf"):
            path = os.path.join(SOURCE_DIR, filename)
            try:
                result = extract_pdf_data(path)
                all_data.append(result)
                print(f"Successfully processed: {filename}")
            except Exception as e:
                print(f"Failed to process {filename}: {e}")

    # Save to CSV using Pandas
    df = pd.DataFrame(all_data)
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\nSuccess! Data saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
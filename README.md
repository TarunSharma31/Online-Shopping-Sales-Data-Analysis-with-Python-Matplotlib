# Pandas Sales Analysis System

A powerful command-line based sales analysis project developed using Python, Pandas, NumPy, and Matplotlib. This project performs different types of sales data analysis and generates reports, charts, and pivot table analysis from Excel datasets.

---

# 📌 Project Description

The **Pandas Sales Analysis System** is a Python-based mini data analytics project designed for analyzing sales records stored in an Excel file.
The system helps users understand business performance through:

* Total sales calculation
* Zone-wise sales analysis
* Product revenue analysis
* Monthly sales trends
* Online vs Offline sales comparison
* Payment mode distribution
* Pivot table analysis
* Data visualization using charts

The project is menu-driven and works completely in the terminal/console environment.

---

# 🎯 Why This Project Was Made

This project was developed for:

* Learning **Data Analysis using Pandas**
* Understanding **real-world business analytics**
* Practicing **Python data handling**
* Working with **Excel datasets**
* Learning **data visualization**
* Performing **grouping, aggregation, and pivot analysis**
* Building beginner-level **data science projects**

It is highly useful for:

* BCA / MCA students
* Python beginners
* Data analytics learners
* College projects
* Practical demonstrations

---

# 🚀 Features

✅ Load Excel sales dataset
✅ Display complete dataset
✅ Dataset information analysis
✅ Total sales calculation
✅ Zone-wise sales reports
✅ Online vs Offline sales analysis
✅ Payment mode distribution analysis
✅ Product-wise revenue generation
✅ Top 5 selling products analysis
✅ Monthly sales trend analysis
✅ Pivot table creation
✅ Export pivot tables to Excel
✅ Bar charts, Pie charts, and Line charts

---

# 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Excel (.xlsx)

---

# 📚 Libraries Used

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as mplt
import os, sys
import msvcrt as msv
import locale
import datetime as dt
```

---

# 📂 Required Files

Make sure these files are present in the same directory:

```bash
pandasproject.py
Records.xlsx
```

---

# 📊 Operations Performed

## 1. Dataset Loading

* Reads Excel file using Pandas
* Checks whether file exists or not

## 2. Data Inspection

* Display full dataset
* Show dataset information

## 3. Sales Analysis

* Total sales calculation
* Zone-wise sales
* Channel-wise sales

## 4. Visualization

* Bar charts
* Pie charts
* Line charts

## 5. Product Analysis

* Product revenue
* Top selling products

## 6. Monthly Trend Analysis

* Monthly sales report
* Sales growth visualization

## 7. Pivot Table Analysis

* Zone vs Payment Mode analysis
* Export pivot report to Excel

---

# 📈 Charts Included

| Chart Type           | Purpose                   |
| -------------------- | ------------------------- |
| Bar Chart            | Zone-wise sales           |
| Pie Chart            | Online/Offline sales      |
| Pie Chart            | Payment mode distribution |
| Horizontal Bar Chart | Product revenue           |
| Line Chart           | Monthly sales trends      |
| Pivot Bar Chart      | Zone vs Payment Mode      |

---

# ▶️ How to Run the Project

## Step 1: Install Python

Download Python from:

[https://www.python.org/downloads/](https://www.python.org/downloads/)

---

## Step 2: Install Required Libraries

Open terminal or command prompt and run:

```bash
pip install pandas numpy matplotlib openpyxl
```

---

## Step 3: Place Excel File

Put your dataset file:

```bash
Records.xlsx
```

inside the project folder.

---

## Step 4: Run the Program

```bash
python pandasproject.py
```

---

# 🖥️ Main Menu Options

```text
1. Show Data
2. Show Dataset Info

Sales Analysis Menu
3. Show Total Sales
4. Show Zone Wise Total Sales
5. Show Zone Wise Total Sales Bar Chart
6. Show Online and Offline Sales
7. Show Online and Offline Sales Pie Chart
8. Show Payment Mode Distribution
9. Show Payment Mode Distribution Chart
A. Product Wise Revenue
B. Product Revenue Chart
C. Top 5 Products
D. Monthly Sales
E. Monthly Sales Chart
F. Pivot Table
G. Pivot Chart
H. Export Excel
X. Exit
```

---

# 📁 Output Files Generated

The project can generate:

```bash
ZPMCA_Excel.xlsx
```


---

# 📌 Sample Dataset Columns

The Excel dataset should contain columns like:

```text
Order_Date
Zone
Channel
Payment_Mode
Product_Name
Quantity
Total_Amount
```

---

# 📖 Learning Concepts Covered

This project covers:

* Pandas DataFrame
* GroupBy Operations
* Aggregation Functions
* Value Counts
* Pivot Tables
* Data Visualization
* Excel File Handling
* Menu-driven Programming
* File Handling
* DateTime Operations

---

# 🔮 Future Improvements

Possible future enhancements:

* GUI version using Tkinter
* Database integration
* Dashboard using Power BI
* Web version using Flask/Django
* Machine learning prediction
* Advanced filtering options
* PDF report generation

---

# 👨‍💻 Author

Developed for learning and educational purposes using Python Data Analytics concepts.
By Tarun Sharma

---

# 📜 License

This project is free to use for educational and learning purposes.

import pandas as pd
import numpy as np
import matplotlib.pyplot as mplt
import os, sys
import msvcrt as msv
import locale
import datetime as dt
FILEName = "Records.xlsx"
data  = ""
def loadData():
    global data
    if os.path.exists(FILEName) == False:
        print("\n\nNo File Exists\n\n")
        return
    data = pd.read_excel(FILEName)

def showDataBase():
    print(f"\n\nShow Data Set -- {FILEName} , Record Details\n\n ")
    print(data.to_string())
    
def showDatasetInfo():
    print(f"\n{FILEName} - Data Set Info\n")
    print(data.info())

def showTotalSales():
    print("\n\nTotal Sales of All Products --\n\n")
    totalsales = data['Total_Amount'].sum()
    print(f"Total Sales ---- {totalsales}")
    print("\n\n_______________________________________\n\n")

def showZoneWiseTotalSales():
    print("\n\nTotal Sales of All Products Zone Wise --\n\n")
    totalZoneSales  = data.groupby('Zone')['Total_Amount'].sum()
    print(f"Total Zone Wise Sales ----")
    print(totalZoneSales)
    print("\n\n_______________________________________\n\n")
    
def showZoneWiseTotalSalesBarChart():
    totalZoneSales  = data.groupby('Zone')['Total_Amount'].sum()
    # totalZoneSales.plot(kind='bar')
    mplt.bar(totalZoneSales.keys(),totalZoneSales,width=0.3)
    mplt.xlabel ("Zone")
    mplt.ylabel("Sales")
    mplt.title( "Zone Wise Sales Report Chart")
    mplt.grid(True,axis="y")
    mplt.show()
    
def showOnlineOfflineSales():
    print("\n\nOnline and Offline Market Sales --\n\n")
    totalChSales  = data.groupby('Channel')['Total_Amount'].sum()
    print(f"Total Online & Offline Sales ----")
    # print("Rs . {}".format(totalChSales,"0,00,000"))
    locale.setlocale(locale.LC_MONETARY, 'en_IN')
    for i in totalChSales.keys():
        x = locale.currency(totalChSales[i],symbol=False,grouping=True)
        print("{0} Sales -- Rs. {1}".format(i,x))
    print("\n\n_______________________________________\n\n")
      
def showOnlineOfflineSalesPieChart():
    print("\n\nOnline and Offline Market Sales Pie Chart --\n\n")
    totalChSales  = data.groupby('Channel')['Total_Amount'].sum()
    print(f"Total Online & Offline Sales ----")
    mplt.pie(totalChSales,labels=totalChSales.keys(),autopct="%1.1f%%",startangle=90)
    mplt.title("Online & Offline Market Sales Pie Chart")
    mplt.show()
    print("\n\n_______________________________________\n\n")

def showPaymentModeDestribution():
    print("\n\nPayment Mode Destribution --\n\n")
    totalPMCount  = data['Payment_Mode'].value_counts()
    s = 0
    print(f"Tatal Payment Mode Destribution Based on Category ----")
    for i in totalPMCount.keys():
        print(i , " ---- " , totalPMCount[i] , " Items")
        s = s + totalPMCount[i]
    print("\nTotal Count -- " , s)
    print("\n\n_______________________________________\n\n")

def showPaymentModeDestributionChart():
    print("\n\nPayment Mode Destribution Pie Chart --\n\n")
    totalPMCount  = data['Payment_Mode'].value_counts()

    mplt.pie(totalPMCount,labels=totalPMCount.keys(),autopct="%1.1f%%",startangle=90)
    mplt.title("Payment Mode Sales Count Pie Chart")
    mplt.show()
    print("\n\n_______________________________________\n\n")

def showProductWiseRevenue():
    print("\n\nProduct Wise Revenue --\n\n")
    totalPWRev = data.groupby("Product_Name")['Total_Amount'].sum()
    totalItem = data.groupby("Product_Name")['Quantity'].sum()
    print(f"Product Wise Revenue Details ----")
    locale.setlocale(locale.LC_MONETARY, 'en_IN')
    for i in totalPWRev.keys():
        x = locale.currency(totalPWRev[i],symbol=False,grouping=True)
        print("{0} --  Rs. {1}".format(i,x))
    print("\n\n_______________________________________\n\n")

def showProductWiseRevenueBarChart():
    print("\n\nProduct Wise Revenue Bar Chart --\n\n")
    totalPWRev = data.groupby("Product_Name")['Total_Amount'].sum()
    mplt.figure(figsize=(15,8))

    mplt.barh(totalPWRev.keys(),totalPWRev,height=0.3) 
    mplt.ylabel ("Product Name")
    mplt.xlabel("Amount")
    mplt.title( "Product Wise Report Chart")
    mplt.grid(True,axis="y")
    mplt.show()
    print("\n\n_______________________________________\n\n")

def showTop5SellingProduct():
    print("\n\nTop 5 Selling Product --\n\n")
    topfive = data.groupby("Product_Name")['Total_Amount'].sum().nlargest(5)
    print(f"Top 5 Selling Product Details ----")
    locale.setlocale(locale.LC_MONETARY, 'en_IN')
    for i in topfive.keys():
        x = locale.currency(topfive[i],symbol=False,grouping=True)
        print("\n{0} --  Rs. {1}".format(i,x))
    print("\n\n_______________________________________\n\n")

def showMonthlySales():
    print("\n\nMonth Wise Sales Report --\n\n")
    data['Order_Date'] = pd.to_datetime(data['Order_Date'])
    monthsales = data.groupby(data['Order_Date'].dt.month_name())['Total_Amount'].sum()
    print(f"Month Wise Sales Details ----")
    locale.setlocale(locale.LC_MONETARY, 'en_IN')
    # print(monthsales.sort_values('Order_Date'))
    for i in monthsales.keys():
        x = locale.currency(monthsales[i],symbol=False,grouping=True)
        print("\n{0} --  Rs. {1}".format(i,x))
        pass 
    print("\n\n_______________________________________\n\n")
    
    
def showMonthlySalesLineChart():
    print("\n\nMonth Wise Sales Report Line Chart --\n\n")
    data['Order_Date'] = pd.to_datetime(data['Order_Date'])
    mplt.figure("Month Wise Sales Report")
    monthsales = data.groupby(data['Order_Date'].dt.month_name())['Total_Amount'].sum()
    monthsales.plot(kind='line',marker="o")
    mplt.title("Month Wise Sales Report")
    mplt.xlabel("Month Name")
    mplt.ylabel("Sales Figure")
    mplt.show()
    print("\n\n_______________________________________\n\n")

def showPivot():
    print("\n\nShow Zone Vs Payment Mode Cross Analysis\n\n")
    p = pd.pivot_table(data,
                       values = 'Total_Amount',
                       index= 'Zone',
                       columns= 'Payment_Mode',
                       aggfunc='sum')
    
    print(p)
    print("\n\n_______________________________________\n\n")


def showPivotChart():
    print("\n\nShow Zone Vs Payment Mode Cross Analysis Chart\n\n")
    p = pd.pivot_table(data,
                       values = 'Total_Amount',
                       index= 'Zone',
                       columns= 'Payment_Mode',
                       aggfunc='sum')
    
    p.plot(kind='bar')
    mplt.xlabel('Zone')
    mplt.ylabel('Total Amount')
    mplt.title('Zone-wise Payment Mode Analysis')
    mplt.xticks(rotation=0)
    mplt.tight_layout()
    mplt.show()
    print("\n\n_______________________________________\n\n")
    
def ExportExcel():
    print("\n\nShow Zone Vs Payment Mode Cross Analysis\n\n")
    p = pd.pivot_table(data,
                       values = 'Total_Amount',
                       index= 'Zone',
                       columns= 'Payment_Mode',
                       aggfunc='sum')
     
    p.to_excel("ZPMCA_Excel.xlsx")
    print("Pivot Table Details Export to Excel File")
    print("\n\n_______________________________________\n\n")
    
    

def MainModule():
    while True:
        print("\n\n====== PANDAS SALES ANALYSIS SYSTEM ======")
        loadData()
        print("1. Show Data")
        print("2. Show Dataset Info")
        print("\nSales Analysis Menu")
        print("3. Show Total Sales")
        print("4. Show Zone Wise Total Sales")
        print("5. Show Zone Wise Total Sales Bar Chart")
        print("6. Show Online and Offline Sales")
        print("7. Show Online and Offline Sales Pie Chart")
        print("8. Show Payment Mode Distribution")
        print("9. Show Payment Mode Distribution Chart")
        print("A. Product Wise Revenue")
        print("B. Product Revenue Chart")
        print("C. Top 5 Products")
        print("D. Monthly Sales")
        print("E. Monthly Sales Chart")
        print("F. Pivot Table")
        print("G. Pivot Chart")
        print("H. Export Excel")
        print("X. Exit")
        ch = msv.getch().upper().decode()

        if ch == '1':
            showDataBase()
        elif ch == '2':
            showDatasetInfo()
        elif ch == '3':
            showTotalSales()
        elif ch == '4':
            showZoneWiseTotalSales()
        elif ch == '5':
            showZoneWiseTotalSalesBarChart()
        elif ch == '6':
            showOnlineOfflineSales()
        elif ch == '7':
            showOnlineOfflineSalesPieChart()
        elif ch == '8':
            showPaymentModeDestribution()
        elif ch == '9':
            showPaymentModeDestributionChart()
        elif ch == 'A':
            showProductWiseRevenue()
        elif ch == 'B':
            showProductWiseRevenueBarChart()
        elif ch == 'C':
            showTop5SellingProduct()
        elif ch == 'D':
            showMonthlySales()
        elif ch == 'E':
            showMonthlySalesLineChart()
        elif ch == 'F':
            showPivot()
        elif ch == 'G':
            showPivotChart()
        elif ch == 'H':
            ExportExcel()
        elif ch == 'X':
            print("\nExiting Program...")
            break
        else:
            print("\nInvalid Choice!")
            
        print("\nPress any key to continue...")
        msv.getch()
        
        if not continue_program():
            break
                
def continue_program():
    print("\n\nDo you want to continue? (Y/N): ", end="")
    ch = msv.getch().upper().decode()
    if ch == 'Y':
        return True
    else:
        print("\nThank you for using the system!")
        return False
    
# Main Module Called
MainModule()

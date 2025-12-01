import pandas as pd
import matplotlib.pyplot as plt
import sys

# --- CONFIGURATION ---
# Ensure these files exist in the same directory
PRODUCT_FILE = 'products.csv'
SALES_FILE = 'sales.csv'
EMP_FILE = 'employees.csv'

def load_data():
    """Reads CSV files into DataFrames"""
    try:
        df_prod = pd.read_csv(PRODUCT_FILE)
        df_sales = pd.read_csv(SALES_FILE)
        df_emp = pd.read_csv(EMP_FILE)
        return df_prod, df_sales, df_emp
    except FileNotFoundError:
        print("Error: One or more CSV files not found. Please create them first.")
        sys.exit()

# --- VISUALIZATION FUNCTIONS (6 Charts) ---

def chart_stock_levels(df_prod):
    """1. Bar Chart: Current Stock Levels"""
    plt.figure(figsize=(10, 6))
    plt.bar(df_prod['Name'], df_prod['Stock_Qty'], color='skyblue')
    plt.title('Current Stock Levels per Product')
    plt.xlabel('Product Name')
    plt.ylabel('Quantity in Stock')
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--')
    plt.show()

def chart_category_distribution(df_prod):
    """2. Pie Chart: Product Categories"""
    category_counts = df_prod['Category'].value_counts()
    plt.figure(figsize=(8, 8))
    plt.pie(category_counts, labels=category_counts.index, autopct='%1.1f%%', startangle=140)
    plt.title('Product Distribution by Category')
    plt.show()

def chart_sales_trend(df_sales):
    """3. Line Chart: Sales over Date"""
    # Group by date to get total sales per day
    daily_sales = df_sales.groupby('Date')['Total_Amount'].sum()
    plt.figure(figsize=(10, 6))
    plt.plot(daily_sales.index, daily_sales.values, marker='o', linestyle='-', color='green')
    plt.title('Daily Sales Trends')
    plt.xlabel('Date')
    plt.ylabel('Total Revenue (INR)')
    plt.grid(True)
    plt.show()

def chart_salary_comparison(df_emp):
    """4. Horizontal Bar Chart: Employee Salaries"""
    plt.figure(figsize=(10, 6))
    plt.barh(df_emp['Name'], df_emp['Salary'], color='salmon')
    plt.title('Employee Salary Comparison')
    plt.xlabel('Salary (INR)')
    plt.ylabel('Employee Name')
    plt.show()

def chart_price_histogram(df_prod):
    """5. Histogram: Price Range Distribution"""
    plt.figure(figsize=(10, 6))
    plt.hist(df_prod['Price'], bins=5, color='purple', edgecolor='black')
    plt.title('Distribution of Product Prices')
    plt.xlabel('Price Range')
    plt.ylabel('Number of Products')
    plt.show()

def chart_performance_scatter(df_emp):
    """6. Scatter Plot: Salary vs Performance"""
    plt.figure(figsize=(10, 6))
    plt.scatter(df_emp['Performance_Score'], df_emp['Salary'], color='red', s=100)
    plt.title('Correlation: Salary vs Performance Score')
    plt.xlabel('Performance Score (1-10)')
    plt.ylabel('Salary')
    plt.grid(True)
    plt.show()

# --- MAIN MENU ---

def main_menu():
    df_prod, df_sales, df_emp = load_data()
    
    while True:
        print("\n" + "="*40)
        print("   RETAIL MANAGEMENT DATA ANALYSIS")
        print("="*40)
        print("1. Show All Data (DataFrames)")
        print("2. Chart: Stock Levels (Bar)")
        print("3. Chart: Category Share (Pie)")
        print("4. Chart: Sales Trend (Line)")
        print("5. Chart: Employee Salaries (Horiz Bar)")
        print("6. Chart: Price Ranges (Histogram)")
        print("7. Chart: Salary vs Performance (Scatter)")
        print("8. Add New Product (CSV Update)")
        print("9. Exit")
        
        choice = input("\nEnter your choice (1-9): ")

        if choice == '1':
            print("\n--- PRODUCT DATA ---")
            print(df_prod)
            print("\n--- SALES DATA ---")
            print(df_sales)
            print("\n--- EMPLOYEE DATA ---")
            print(df_emp)
        elif choice == '2':
            chart_stock_levels(df_prod)
        elif choice == '3':
            chart_category_distribution(df_prod)
        elif choice == '4':
            chart_sales_trend(df_sales)
        elif choice == '5':
            chart_salary_comparison(df_emp)
        elif choice == '6':
            chart_price_histogram(df_prod)
        elif choice == '7':
            chart_performance_scatter(df_emp)
        elif choice == '8':
            # Example of writing back to CSV
            pid = input("Enter ID: ")
            name = input("Enter Name: ")
            cat = input("Enter Category: ")
            price = input("Enter Price: ")
            stock = input("Enter Stock: ")
            
            # Append to file
            with open(PRODUCT_FILE, 'a') as f:
                f.write(f"\n{pid},{name},{cat},{price},{stock}")
            print("Data saved! Reloading...")
            df_prod, df_sales, df_emp = load_data() # Reload data
        elif choice == '9':
            print("Exiting System. Goodbye!")
            break
        else:
            print("Invalid Choice. Try again.")

if __name__ == "__main__":
    main_menu()
# 📊 Retail Management Data Analysis System

A comprehensive Python-based data analysis and visualization system for retail management, featuring interactive charts, data management, and CSV file operations using pandas and matplotlib.

## 🎯 Project Overview

This application provides a complete solution for analyzing retail business data across three key domains:
- **Product Management**: Track inventory, pricing, and categorization
- **Sales Analytics**: Monitor sales trends and revenue patterns
- **Employee Performance**: Analyze salary correlation with performance metrics

## ✨ Features

### 📈 Data Visualization (6 Chart Types)
1. **Bar Chart**: Current stock levels per product
2. **Pie Chart**: Product distribution by category
3. **Line Chart**: Daily sales trends over time
4. **Horizontal Bar Chart**: Employee salary comparison
5. **Histogram**: Product price range distribution
6. **Scatter Plot**: Salary vs performance correlation

### 💾 Data Management
- View all data from multiple CSV files
- Add new products dynamically
- Automatic data reload after updates
- CSV file persistence

### 📁 Data Sources
- `products.csv` - Product inventory and pricing
- `sales.csv` - Sales transactions and revenue
- `employees.csv` - Employee details and performance

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone or Download the Project
```bash
# Navigate to the project directory
cd retail_management_system
```

### Step 2: Install Dependencies
```bash
# Install required packages
pip install pandas matplotlib

# OR using requirements.txt (recommended)
pip install -r requirements.txt
```

### Step 3: Verify Data Files
Ensure the following CSV files exist in the project directory:
- `products.csv`
- `sales.csv`
- `employees.csv`

## 📋 Execution Guide

### Basic Execution
```bash
# Run the application
python main.py
```

### Execution Options

The application runs in interactive mode with a menu-driven interface. After launching, you'll see:

```
========================================
   RETAIL MANAGEMENT DATA ANALYSIS
========================================
1. Show All Data (DataFrames)
2. Chart: Stock Levels (Bar)
3. Chart: Category Share (Pie)
4. Chart: Sales Trend (Line)
5. Chart: Employee Salaries (Horiz Bar)
6. Chart: Price Ranges (Histogram)
7. Chart: Salary vs Performance (Scatter)
8. Add New Product (CSV Update)
9. Exit

Enter your choice (1-9):
```

### Menu Options Explained

| Option | Description | Use Case |
|--------|-------------|----------|
| **1** | Display all DataFrames | Quick overview of all data |
| **2** | Stock Levels Bar Chart | Inventory management |
| **3** | Category Distribution Pie Chart | Product portfolio analysis |
| **4** | Sales Trend Line Chart | Revenue pattern identification |
| **5** | Employee Salary Bar Chart | Compensation comparison |
| **6** | Price Distribution Histogram | Pricing strategy analysis |
| **7** | Salary vs Performance Scatter | Performance correlation |
| **8** | Add New Product | Inventory expansion |
| **9** | Exit Application | Close the program |

## 📚 Use Cases & Examples

### Use Case 1: Inventory Management
**Scenario**: Check which products need restocking

**Steps**:
1. Run `python main.py`
2. Select option `2` (Stock Levels Chart)
3. View the bar chart showing current stock quantities
4. Identify products with low stock levels

**Example Output**:
```
Current Stock Levels per Product
- Laptop: 15 units
- Mouse: 50 units
- Keyboard: 30 units
- Smartphone: 20 units
- Headphones: 25 units
- SmartWatch: 10 units
```

### Use Case 2: Sales Performance Analysis
**Scenario**: Analyze daily revenue trends

**Steps**:
1. Run the application
2. Select option `4` (Sales Trend Line Chart)
3. Review the line graph showing sales over time
4. Identify peak and low sales periods

**Example Data**:
```
Date         | Total Revenue
-------------|---------------
2023-10-01   | ₹90,000
2023-10-02   | ₹27,500
2023-10-03   | ₹6,000
2023-10-04   | ₹45,000
2023-10-05   | ₹4,800
```

### Use Case 3: Product Portfolio Optimization
**Scenario**: Understand product category distribution

**Steps**:
1. Launch the application
2. Select option `3` (Category Share Pie Chart)
3. Analyze which categories dominate your inventory
4. Make strategic decisions about product mix

**Example Distribution**:
- Electronics: 33.3%
- Accessories: 33.3%
- Audio: 16.7%
- Wearables: 16.7%

### Use Case 4: HR Performance Review
**Scenario**: Evaluate if salary aligns with performance

**Steps**:
1. Start the application
2. Select option `7` (Salary vs Performance Scatter)
3. Identify outliers (high salary/low performance or vice versa)
4. Make compensation adjustment decisions

**Example Insights**:
```
Employee | Salary  | Performance | Status
---------|---------|-------------|--------
Amit     | ₹25,000 | 8/10       | ✅ Aligned
Priya    | ₹45,000 | 9/10       | ✅ Aligned
Rohan    | ₹22,000 | 7/10       | ✅ Aligned
Sita     | ₹20,000 | 6/10       | ⚠️ Review
Varun    | ₹35,000 | 8/10       | ✅ Aligned
```

### Use Case 5: Adding New Products
**Scenario**: Expand inventory with new items

**Steps**:
1. Run the application
2. Select option `8` (Add New Product)
3. Enter product details when prompted:
   ```
   Enter ID: P107
   Enter Name: Tablet
   Enter Category: Electronics
   Enter Price: 30000
   Enter Stock: 12
   ```
4. Data is saved to `products.csv` automatically
5. System reloads data to reflect changes

## 🎬 Live Demo Examples

### Example 1: Complete Workflow
```bash
$ python main.py

========================================
   RETAIL MANAGEMENT DATA ANALYSIS
========================================
1. Show All Data (DataFrames)
...
9. Exit

Enter your choice (1-9): 1

--- PRODUCT DATA ---
  Product_ID        Name      Category  Price  Stock_Qty
0       P101      Laptop  Electronics  45000         15
1       P102       Mouse  Accessories    500         50
2       P103    Keyboard  Accessories   1200         30
3       P104  Smartphone  Electronics  25000         20
4       P105  Headphones        Audio   2000         25
5       P106  SmartWatch    Wearables   5000         10

--- SALES DATA ---
  Sale_ID Product_ID        Date  Quantity_Sold  Total_Amount
0    S001       P101  2023-10-01              2         90000
1    S002       P102  2023-10-02              5          2500
2    S003       P104  2023-10-02              1         25000
3    S004       P105  2023-10-03              3          6000
4    S005       P101  2023-10-04              1         45000
5    S006       P103  2023-10-05              4          4800

--- EMPLOYEE DATA ---
  Emp_ID   Name  Department  Salary  Performance_Score
0   E001   Amit       Sales   25000                  8
1   E002  Priya  Management   45000                  9
2   E003  Rohan       Sales   22000                  7
3   E004   Sita   Logistics   20000                  6
4   E005  Varun          IT   35000                  8

Enter your choice (1-9): 2
[Bar chart window opens showing stock levels]

Enter your choice (1-9): 8
Enter ID: P107
Enter Name: Wireless Charger
Enter Category: Accessories
Enter Price: 1500
Enter Stock: 40
Data saved! Reloading...

Enter your choice (1-9): 9
Exiting System. Goodbye!
```

### Example 2: Quick Stock Check
```bash
$ python main.py
# Select option 2 immediately
Enter your choice (1-9): 2
# View bar chart showing stock levels
# Close chart window
Enter your choice (1-9): 9
```

### Example 3: Multiple Chart Analysis
```bash
$ python main.py
# View stock levels
Enter your choice (1-9): 2
[Close chart]

# View category distribution
Enter your choice (1-9): 3
[Close chart]

# View sales trends
Enter your choice (1-9): 4
[Close chart]

# Exit
Enter your choice (1-9): 9
```

## 🗂️ Data File Formats

### products.csv
```csv
Product_ID,Name,Category,Price,Stock_Qty
P101,Laptop,Electronics,45000,15
P102,Mouse,Accessories,500,50
```

### sales.csv
```csv
Sale_ID,Product_ID,Date,Quantity_Sold,Total_Amount
S001,P101,2023-10-01,2,90000
S002,P102,2023-10-02,5,2500
```

### employees.csv
```csv
Emp_ID,Name,Department,Salary,Performance_Score
E001,Amit,Sales,25000,8
E002,Priya,Management,45000,9
```

## 🛠️ Technical Details

### Technologies Used
- **Python 3.x**: Core programming language
│   └── chart_performance_scatter()
└── main_menu()              # Interactive menu system
```

### Error Handling
- FileNotFoundError: Gracefully exits if CSV files are missing
- Input validation for menu choices
- Automatic data reload after CSV modifications

## 📊 Sample Insights

### Key Metrics
- **Total Products**: 6
- **Total Sales Transactions**: 6
- **Total Employees**: 5
- **Average Product Price**: ₹13,117
- **Total Revenue (Sample Period)**: ₹1,73,300
- **Average Employee Salary**: ₹29,400

### Business Intelligence
- **Most stocked item**: Mouse (50 units)
- **Highest value product**: Laptop (₹45,000)
- **Top performer**: Priya (9/10, ₹45,000)
- **Most popular category**: Electronics & Accessories (tie)

## 🚨 Troubleshooting

### Issue: "CSV files not found"
**Solution**: Ensure all three CSV files are in the same directory as `main.py`

### Issue: Charts not displaying
**Solution**: 
```bash
# Reinstall matplotlib
pip uninstall matplotlib
pip install matplotlib
```

### Issue: Import errors
**Solution**: 
```bash
# Install/upgrade pandas
pip install --upgrade pandas matplotlib
```

## 🎓 Learning Objectives

This project demonstrates:
- ✅ CSV file handling with pandas
- ✅ Data visualization with matplotlib (6 chart types)
- ✅ Interactive menu-driven applications
- ✅ DataFrame operations and manipulation
- ✅ File I/O operations
- ✅ Error handling and validation
- ✅ Modular function design

## 📝 Future Enhancements

- [ ] Export charts as PNG/PDF
- [ ] Database integration (SQLite/MySQL)
- [ ] Advanced filtering and search
- [ ] Data export to Excel
- [ ] Web-based dashboard (Flask/Django)
- [ ] Predictive analytics using ML
- [ ] Multi-user authentication

## 📄 License

This project is open-source and available for educational purposes.

## 👤 Author

Created as a Python assignment demonstrating data analysis and visualization capabilities.

---

**Happy Analyzing! 📊✨**

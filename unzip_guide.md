# 📦 How to Extract and Run Python Assignment Projects

This guide will help you extract and run the Python data analytics projects on **Windows**, **macOS**, or **Linux**.

## 🎯 What's Inside

This zip contains two complete Python data analytics projects:
- **Retail Management System** - Inventory and sales analytics with 6 visualizations
- **OTT Analytics Dashboard** - Streaming platform analytics with business intelligence

---

## 📂 Extraction Instructions

### Windows

**Method 1: Right-Click (Built-in)**
1. Right-click on `python_assignment.zip`
2. Select **"Extract All..."**
3. Choose destination folder
4. Click **"Extract"**

**Method 2: Double-Click**
1. Double-click `python_assignment.zip`
2. Click **"Extract all"** in the toolbar
3. Choose location and extract

**Method 3: Command Prompt/PowerShell**
```cmd
# PowerShell
Expand-Archive -Path "python_assignment.zip" -DestinationPath "."

# Command Prompt (Windows 10+)
tar -xf python_assignment.zip
```

---

### macOS

**Method 1: Double-Click (Built-in)**
1. Double-click `python_assignment.zip`
2. Archive Utility automatically extracts it

**Method 2: Terminal**
```bash
unzip python_assignment.zip
```

---

### Linux

```bash
unzip python_assignment.zip
```

If `unzip` is not installed:
```bash
# Ubuntu/Debian
sudo apt install unzip

# Fedora/RHEL
sudo dnf install unzip
```

---

## 📁 Extracted Structure

After extraction, you'll have:

```
python_assignment/
├── retail_management_system/
│   ├── main.py                    # Main application
│   ├── README.md                  # Full documentation
│   ├── requirements.txt           # Dependencies
│   ├── products.csv              # 30 products
│   ├── employees.csv             # 20 employees
│   └── sales.csv                 # 40 transactions
│
└── ott_analytics_dashboard/
    ├── main.py                    # Main application
    ├── README.md                  # Full documentation
    ├── requirements.txt           # Dependencies
    ├── content_library.csv       # 30 shows/movies
    ├── subscribers.csv           # 40 users
    └── financials.csv            # 12 months data
```

---

## 🚀 Running the Projects

### Prerequisites
- **Python 3.7+** (Download from https://python.org)
- **pip** (comes with Python)

### Step 1: Install Dependencies

**Windows (Command Prompt or PowerShell):**
```cmd
cd python_assignment\retail_management_system
pip install -r requirements.txt
```

**macOS/Linux (Terminal):**
```bash
cd python_assignment/retail_management_system
pip install -r requirements.txt
```

### Step 2: Run the Application

**Windows:**
```cmd
python main.py
```

**macOS/Linux:**
```bash
python3 main.py
```

### For OTT Analytics Dashboard

Same process, just change directory:
```bash
cd python_assignment/ott_analytics_dashboard
pip install -r requirements.txt
python main.py
```

---

## 📊 Project Features

### 🛍️ Retail Management System

**6 Interactive Visualizations:**
1. **Bar Chart** - Stock levels across 30 products
2. **Pie Chart** - Product category distribution
3. **Line Chart** - Sales trends over time
4. **Horizontal Bar** - Employee salary comparison
5. **Histogram** - Price range distribution
6. **Scatter Plot** - Salary vs performance correlation

**Menu Options:**
- View all data (products, sales, employees)
- Generate analytics charts
- Add new products
- Export-ready visualizations

---

### 📺 OTT Analytics Dashboard

**6 Advanced Visualizations:**
1. **Bar Chart** - Genre popularity by views
2. **Donut Chart** - Subscription plan distribution
3. **Scatter Plot** - IMDb rating vs viewership (with annotations)
4. **Multi-Line Chart** - Revenue streams & cost comparison
5. **Histogram** - User age demographics
6. **Horizontal Bar** - Regional engagement metrics

**Business Intelligence:**
- Content strategy insights
- Financial performance monitoring
- Subscriber analytics
- Audience profiling

---

## 🎨 Sample Output

Both projects feature:
- ✅ Professional ggplot-style visualizations
- ✅ Interactive menu-driven interface
- ✅ Real-world sample data
- ✅ CSV data management
- ✅ Business intelligence insights

---

## 🆘 Troubleshooting

### "Python not found"
**Solution**: Install Python from https://python.org
- ✅ During installation, check **"Add Python to PATH"**

### "pip not found"
**Solution**:
```bash
python -m ensurepip --upgrade
```

### Import errors
**Solution**:
```bash
pip install pandas matplotlib
```

### Charts not displaying
**Solution**:
```bash
pip install --upgrade matplotlib
```

### Permission errors (macOS/Linux)
**Solution**: Use `pip3` or `python3`:
```bash
pip3 install -r requirements.txt
python3 main.py
```

---

## � Documentation

Each project includes a comprehensive **README.md** with:
- Project overview and features
- Complete installation guide
- Execution options and menu reference
- 5-7 detailed use cases with examples
- Live demo walkthroughs
- Data file specifications
- Technical architecture
- Sample business insights
- Troubleshooting guide

**Read the README files for detailed information!**

---

## 💡 Quick Start Commands

```bash
# Extract (if not already done)
unzip python_assignment.zip

# Navigate to a project
cd python_assignment/retail_management_system

# Install dependencies
pip install pandas matplotlib

# Run application
python main.py
```

---

## 🎯 What to Expect

**Retail Management System:**
- Analyze 30 products across 5 categories
- Track 40 sales transactions
- Review 20 employee performance records
- Generate professional charts
- Make data-driven business decisions

**OTT Analytics Dashboard:**
- Explore 30 shows/movies catalog
- Analyze 40 subscriber profiles
- Monitor 12 months of financial data
- Identify content trends
- Optimize revenue strategies

---

## 🌟 Key Highlights

- **Production-ready code** - Clean, modular, well-documented
- **Professional visualizations** - Multiple chart types with styling
- **Real-world data** - Realistic samples for meaningful insights
- **Business intelligence** - Actionable recommendations
- **Portfolio-ready** - Suitable for GitHub, resumes, presentations

---

## 📚 Technologies Used

Both projects demonstrate:
- **Python 3.x** - Core programming
- **pandas** - Data manipulation and analysis
- **matplotlib** - Advanced visualization with ggplot theme
- **CSV handling** - File I/O operations
- **Interactive CLI** - Menu-driven architecture

---

## ✨ Getting Started (5 Minutes)

1. **Extract** the zip file
2. **Open terminal/command prompt**
3. **Navigate** to project folder
4. **Install** dependencies: `pip install -r requirements.txt`
5. **Run** the app: `python main.py`
6. **Explore** the interactive menu!

---

## 📞 Need Help?

1. Check the **README.md** in each project folder
2. Verify Python installation: `python --version`
3. Verify pip installation: `pip --version`
4. Reinstall dependencies: `pip install --upgrade pandas matplotlib`

---

**Happy Analyzing! 📊✨**

Both projects showcase professional Python data analytics capabilities with comprehensive documentation and real-world applications.

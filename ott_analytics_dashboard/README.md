# 📺 StreamStats: OTT Analytics Dashboard

A comprehensive Python-based analytics and visualization platform for streaming media services (OTT platforms). Analyze content performance, subscriber demographics, revenue trends, and audience engagement using interactive charts and data-driven insights.

## 🎯 Project Overview

**StreamStats** is a business intelligence tool designed for Over-The-Top (OTT) streaming platforms like Netflix, Prime Video, or Disney+. It provides powerful analytics across three core domains:

- **📚 Content Analytics**: Track genre popularity, ratings correlation, and viewership patterns
- **👥 Audience Insights**: Analyze subscriber demographics, regional engagement, and plan distribution
- **💰 Financial Performance**: Monitor revenue streams, growth trends, and operational costs

## ✨ Key Features

### 📊 Advanced Visualizations (6 Chart Types)
1. **Bar Chart**: Genre popularity by total views
2. **Donut Chart**: Subscription plan distribution (Premium/Standard/Basic)
3. **Scatter Plot**: IMDb rating vs viewership correlation with annotations
4. **Multi-Line Chart**: Revenue streams and cost comparison over time
5. **Histogram**: User age demographics and distribution
6. **Horizontal Bar Chart**: Regional engagement metrics

### 🎨 Enhanced User Experience
- **Professional aesthetics** with ggplot style theme
- **Interactive annotations** on scatter plots showing content titles
- **Color-coded visualizations** for better data comprehension
- **Donut chart** design (modern alternative to pie charts)

### 💾 Data Management
- View all datasets in tabular format
- Add new subscribers dynamically
- Automatic data reload after updates
- CSV-based persistent storage

### 📁 Data Sources
- `content_library.csv` - Content catalog with ratings and viewership
- `subscribers.csv` - User demographics and engagement metrics
- `financials.csv` - Monthly revenue, costs, and subscriber acquisition

## 🚀 Installation

### Prerequisites
- **Python 3.7+**
- **pip** (Python package manager)

### Step 1: Navigate to Project Directory
```bash
cd ott_analytics_dashboard
```

### Step 2: Install Dependencies
```bash
# Install required packages
pip install pandas matplotlib

# OR using requirements.txt (recommended)
pip install -r requirements.txt
```

### Step 3: Verify Data Files
Ensure these CSV files exist in the project directory:
- ✅ `content_library.csv`
- ✅ `subscribers.csv`
- ✅ `financials.csv`

## 📋 Execution Guide

### Basic Execution
```bash
# Run the analytics dashboard
python main.py
```

### Interactive Menu

Upon launch, you'll see:

```
==================================================
  STREAM-STATS: OTT ANALYTICS DASHBOARD
==================================================
1. View Source Dataframes
2. Analytics: Genre Popularity (Bar)
3. Analytics: Subscription Plans (Donut Chart)
4. Analytics: Quality vs Views (Scatter Plot)
5. Business: Revenue & Cost Trends (Multi-Line)
6. Audience: User Age Groups (Histogram)
7. Audience: Regional Engagement (Horiz Bar)
8. Data Entry: Add New Subscriber
9. Exit

Select Analysis Tool (1-9):
```

### Menu Options Reference

| Option | Feature | Business Value |
|--------|---------|----------------|
| **1** | View All DataFrames | Quick data inspection |
| **2** | Genre Popularity | Content strategy planning |
| **3** | Subscription Plans | Revenue model analysis |
| **4** | Rating vs Views | Quality impact assessment |
| **5** | Revenue Trends | Financial health monitoring |
| **6** | Age Demographics | Target audience profiling |
| **7** | Regional Engagement | Geographic expansion insights |
| **8** | Add Subscriber | User database management |
| **9** | Exit Application | Close the dashboard |

## 📚 Use Cases & Examples

### Use Case 1: Content Strategy Optimization
**Scenario**: Identify which genres to invest in for maximum viewership

**Steps**:
1. Run `python main.py`
2. Select option `2` (Genre Popularity)
3. Analyze the bar chart showing total views by genre
4. Prioritize content acquisition/production for top-performing genres

**Example Insights**:
```
Genre Performance (Total Views):
- Comedy: 38,000 views (Friends + The Office)
- Sci-Fi: 24,500 views (Stranger Things + Dark)
- Crime: 12,000 views (Money Heist)
- Thriller: 14,000 views (Squid Game)

Action: Invest more in Comedy and Sci-Fi content
```

### Use Case 2: Subscription Revenue Analysis
**Scenario**: Understand subscriber plan distribution to optimize pricing

**Steps**:
1. Launch the application
2. Select option `3` (Subscription Plans Donut Chart)
3. Review the percentage breakdown of Basic/Standard/Premium users
4. Develop targeted upgrade campaigns

**Example Distribution**:
```
Current Plan Split:
- Premium: 37.5% (3 subscribers)
- Basic: 37.5% (3 subscribers)  
- Standard: 25.0% (2 subscribers)

Strategy: Convert Basic users to Standard with feature highlights
```

### Use Case 3: Quality Impact Assessment
**Scenario**: Determine if higher-rated content drives more views

**Steps**:
1. Start the dashboard
2. Select option `4` (Quality vs Views Scatter Plot)
3. Examine correlation between IMDb ratings and viewership
4. Identify outliers (high rating/low views or vice versa)

**Example Analysis**:
```
High Rating + High Views:
- Friends (8.9 rating, 20,000 views) ✅ Winner
- The Office (9.0 rating, 18,000 views) ✅ Winner

High Rating + Low Views:
- Dark (8.8 rating, 9,500 views) ⚠️ Marketing opportunity

Low Rating + High Views:
- Bridgerton (7.3 rating, 11,000 views) ✅ Mass appeal
```

### Use Case 4: Financial Performance Monitoring
**Scenario**: Track revenue growth and cost management

**Steps**:
1. Run the application
2. Select option `5` (Revenue & Cost Trends)
3. Analyze multi-line chart showing ad revenue, subscription revenue, and server costs
4. Identify profitability trends and cost optimization needs

**Example Metrics (6-month trend)**:
```
Month | New Subs | Ad Revenue | Sub Revenue | Server Cost | Net Profit
------|----------|------------|-------------|-------------|------------
Jan   | 120      | ₹50,000    | ₹1,20,000   | ₹40,000     | ₹1,30,000
Jun   | 220      | ₹80,000    | ₹2,20,000   | ₹55,000     | ₹2,45,000

Growth: 83% increase in new subscribers
        60% increase in ad revenue
        83% increase in subscription revenue
        38% increase in server costs

Insight: Healthy growth with manageable cost scaling
```

### Use Case 5: Audience Demographics Analysis
**Scenario**: Understand age distribution for targeted marketing

**Steps**:
1. Launch the dashboard
2. Select option `6` (Age Demographics Histogram)
3. Identify dominant age groups
4. Tailor content recommendations and marketing campaigns

**Example Distribution**:
```
Age Groups:
- 10-20: 3 users (37.5%) - Teenagers
- 20-30: 3 users (37.5%) - Young adults
- 30-40: 1 user (12.5%) - Middle-aged
- 40-50: 1 user (12.5%) - Mature audience

Target: Young demographic (75% under 30)
Content Strategy: Focus on trending shows, social themes
```

### Use Case 6: Regional Expansion Planning
**Scenario**: Identify high-engagement regions for infrastructure investment

**Steps**:
1. Start the application
2. Select option `7` (Regional Engagement)
3. Review average watch hours by region
4. Prioritize server expansion and marketing budgets

**Example Regional Data**:
```
Region | Avg Watch Hours/User | Action
-------|---------------------|--------
North  | 41.7 hours          | Strong engagement - Maintain
West   | 37.5 hours          | High potential - Expand
East   | 25.0 hours          | Growing market - Monitor
South  | 15.0 hours          | Low engagement - Investigate

Strategy: Boost South region content localization
```

### Use Case 7: Adding New Subscribers
**Scenario**: Onboard new users to the platform

**Steps**:
1. Run the application
2. Select option `8` (Add New Subscriber)
3. Enter user details when prompted:
   ```
   User ID: U009
   Name: Ananya
   Plan (Basic/Standard/Premium): Premium
   Age: 26
   Region: East
   Watch Hours: 55
   ```
4. Data is automatically saved to `subscribers.csv`
5. System reloads for updated analytics

## 🎬 Live Demo Examples

### Example 1: Complete Analytics Session
```bash
$ python main.py

==================================================
  STREAM-STATS: OTT ANALYTICS DASHBOARD
==================================================
1. View Source Dataframes
...
9. Exit

Select Analysis Tool (1-9): 1

--- CONTENT LIBRARY ---
  Content_ID             Title    Genre  IMDb_Rating  Total_Views  Release_Year
0       C001  Stranger Things   Sci-Fi          8.7        15000          2016
1       C002        The Crown    Drama          8.6         8000          2016
2       C003      Money Heist    Crime          8.2        12000          2017
3       C004           Friends   Comedy          8.9        20000          1994
4       C005              Dark   Sci-Fi          8.8         9500          2017
5       C006        The Office   Comedy          9.0        18000          2005
6       C007        Squid Game  Thriller          8.0        14000          2021
7       C008        Bridgerton  Romance          7.3        11000          2020

--- SUBSCRIBER DATA ---
  User_ID   Name  Plan_Type  Age Region  Monthly_Watch_Hours
0    U001   Arav    Premium   24  North                   45
1    U002   Zara      Basic   16  South                   20
2    U003 Ishaan   Standard   35   West                   15
3    U004   Mira    Premium   28  North                   50
4    U005  Kabir      Basic   15   East                   25

--- FINANCIALS ---
  Month  New_Subs  Ad_Revenue  Sub_Revenue  Server_Cost
0   Jan       120       50000       120000        40000
1   Feb       150       55000       150000        42000
2   Mar       110       48000       110000        38000
3   Apr       180       60000       180000        45000
4   May       200       75000       200000        50000
5   Jun       220       80000       220000        55000

Select Analysis Tool (1-9): 2
[Bar chart opens showing Comedy leading with 38,000 views]

Select Analysis Tool (1-9): 4
[Scatter plot opens with annotated content titles]
[Shows Friends and The Office as top performers]

Select Analysis Tool (1-9): 5
[Multi-line chart shows 83% revenue growth Jan-Jun]

Select Analysis Tool (1-9): 9
```

### Example 2: Quick Genre Analysis
```bash
$ python main.py
Select Analysis Tool (1-9): 2
[View genre popularity bar chart]
[Close window]
Select Analysis Tool (1-9): 9
```

### Example 3: Comprehensive Business Review
```bash
$ python main.py

# Content Performance
Select Analysis Tool (1-9): 2
[Genre popularity analysis]

# Monetization Analysis
Select Analysis Tool (1-9): 3
[Plan distribution review]

# Financial Health
Select Analysis Tool (1-9): 5
[Revenue and cost trends]

# Audience Understanding
Select Analysis Tool (1-9): 6
[Age demographics]

Select Analysis Tool (1-9): 7
[Regional engagement]

Select Analysis Tool (1-9): 9
```

## 🗂️ Data File Specifications

### content_library.csv
**Purpose**: Content catalog with performance metrics

```csv
Content_ID,Title,Genre,IMDb_Rating,Total_Views,Release_Year
C001,Stranger Things,Sci-Fi,8.7,15000,2016
C002,The Crown,Drama,8.6,8000,2016
C003,Money Heist,Crime,8.2,12000,2017
```

**Fields**:
- `Content_ID`: Unique content identifier
- `Title`: Show/movie name
- `Genre`: Content category
- `IMDb_Rating`: Quality score (1-10)
- `Total_Views`: Cumulative viewership count
- `Release_Year`: Original release date

### subscribers.csv
**Purpose**: User demographic and engagement data

```csv
User_ID,Name,Plan_Type,Age,Region,Monthly_Watch_Hours
U001,Arav,Premium,24,North,45
U002,Zara,Basic,16,South,20
U003,Ishaan,Standard,35,West,15
```

**Fields**:
- `User_ID`: Unique user identifier
- `Name`: Subscriber name
- `Plan_Type`: Basic | Standard | Premium
- `Age`: User age (years)
- `Region`: Geographic location (North/South/East/West)
- `Monthly_Watch_Hours`: Average viewing time

### financials.csv
**Purpose**: Business performance and cost metrics

```csv
Month,New_Subs,Ad_Revenue,Sub_Revenue,Server_Cost
Jan,120,50000,120000,40000
Feb,150,55000,150000,42000
Mar,110,48000,110000,38000
```

**Fields**:
- `Month`: Reporting period
- `New_Subs`: New subscriber acquisition count
- `Ad_Revenue`: Advertising income (INR)
- `Sub_Revenue`: Subscription income (INR)
- `Server_Cost`: Infrastructure expenses (INR)

## 🛠️ Technical Architecture

### Technologies Used
- **Python 3.x**: Core programming language
- **pandas**: Data manipulation and aggregation
- **matplotlib**: Advanced data visualization with ggplot styling

### System Architecture
```
main.py
├── load_data()                          # Multi-source CSV loading
├── Content Analytics
│   ├── chart_genre_popularity()         # Aggregated bar chart
│   └── chart_rating_vs_views()          # Annotated scatter plot
├── Audience Analytics
│   ├── chart_plan_distribution()        # Donut chart
│   ├── chart_age_demographics()         # Histogram
│   └── chart_watch_time_by_region()     # Horizontal bar
├── Financial Analytics
│   └── chart_revenue_growth()           # Multi-line chart
└── main_menu()                          # Interactive CLI
```

### Design Patterns
- **Separation of Concerns**: Each chart has dedicated function
- **DRY Principle**: Centralized data loading
- **Error Handling**: Graceful CSV file validation
- **Theming**: Global ggplot style for consistency
- **Modularity**: Easy to add new analytics functions

### Advanced Features
- **Chart Annotations**: Scatter plot labels with content titles
- **Color Customization**: Unique color schemes per chart
- **Donut Chart**: Modern alternative to traditional pie charts
- **Multi-line Plotting**: Compare multiple metrics simultaneously
- **Grouped Aggregations**: GroupBy operations for insights

## 📊 Sample Business Insights

### Content Performance
- **Top Genre**: Comedy (38,000 total views)
- **Highest Rated**: The Office (9.0 IMDb rating)
- **Most Viewed**: Friends (20,000 views)
- **Underperforming**: The Crown (8.6 rating, only 8,000 views)

### Subscriber Base
- **Total Users**: 8 (sample dataset)
- **Average Age**: 25 years
- **Dominant Demographic**: 75% under 30 years old
- **Plan Split**: 37.5% Premium, 37.5% Basic, 25% Standard
- **Most Engaged Region**: North (41.7 avg hours/user)

### Financial Metrics
- **New Subscriber Growth**: 83% increase (Jan to Jun)
- **Ad Revenue Growth**: 60% increase
- **Subscription Revenue Growth**: 83% increase
- **Server Cost Increase**: 38% (efficient scaling)
- **Total Revenue (Jun)**: ₹3,00,000
- **Net Profit (Jun)**: ₹2,45,000

### Strategic Recommendations
1. **Content**: Acquire more Comedy and Sci-Fi titles
2. **Marketing**: Target 18-30 age demographic
3. **Regional**: Investigate South region low engagement
4. **Monetization**: Convert Basic → Standard users
5. **Quality**: Promote high-rated content like "Dark"

## 🚨 Troubleshooting

### Issue: "CSV files missing"
**Solution**: Ensure all three CSV files are in the same directory as `main.py`
```bash
ls -la
# Should see: content_library.csv, subscribers.csv, financials.csv
```

### Issue: Charts not displaying
**Solution**: 
```bash
# Reinstall matplotlib
pip uninstall matplotlib
pip install matplotlib

# Or try switching backend
export MPLBACKEND=TkAgg
python main.py
```

### Issue: Import errors (pandas/matplotlib)
**Solution**: 
```bash
# Install/upgrade dependencies
pip install --upgrade pandas matplotlib

# Or use requirements.txt
pip install -r requirements.txt
```

### Issue: CSV encoding errors
**Solution**: Ensure CSV files are UTF-8 encoded
```bash
file -I content_library.csv
# Should show: charset=utf-8
```

## 🎓 Learning Objectives

This project demonstrates advanced Python concepts:

- ✅ **Data Analysis**: Pandas GroupBy, aggregations, multi-DataFrame operations
- ✅ **Visualization**: 6 chart types including donut, scatter, multi-line
- ✅ **Styling**: ggplot theme, custom colors, annotations
- ✅ **Business Intelligence**: KPI tracking, trend analysis, correlation studies
- ✅ **File I/O**: CSV read/write operations with data persistence
- ✅ **Interactive CLI**: Menu-driven architecture
- ✅ **Error Handling**: FileNotFoundError management
- ✅ **Code Organization**: Modular function design with clear separation

## 🌟 Advanced Features Showcase

### 1. Donut Chart Implementation
Unlike basic pie charts, this uses matplotlib's `Circle` artist for modern visualization:
```python
centre_circle = plt.Circle((0,0),0.70,fc='white')
fig.gca().add_artist(centre_circle)
```

### 2. Scatter Plot Annotations
Each point is labeled with content titles for instant identification:
```python
for i, txt in enumerate(df_c['Title']):
    plt.annotate(txt, (df_c['IMDb_Rating'].iloc[i], ...))
```

### 3. Multi-Line Financial Tracking
Overlay multiple metrics with different markers for comparison:
```python
plt.plot(..., marker='o')   # Circles for ad revenue
plt.plot(..., marker='s')   # Squares for subscriptions
plt.plot(..., marker='x', linestyle='--')  # X's for costs
```

## 📝 Future Enhancements

### Phase 1: Advanced Analytics
- [ ] Churn prediction using ML (scikit-learn)
- [ ] Recommendation engine based on viewing patterns
- [ ] Cohort analysis for retention tracking
- [ ] A/B testing framework for content experiments

### Phase 2: Data Integration
- [ ] Database backend (PostgreSQL/MongoDB)
- [ ] Real-time data streaming (Apache Kafka)
- [ ] API integration with external rating services
- [ ] Automated data pipelines (Apache Airflow)

### Phase 3: Visualization
- [ ] Web dashboard (Plotly Dash / Streamlit)
- [ ] Export charts as PNG/PDF/SVG
- [ ] Interactive filters and drill-downs
- [ ] Geospatial heatmaps for regional analysis

### Phase 4: Business Features
- [ ] Automated email reports (weekly/monthly)
- [ ] Alerting system for KPI thresholds
- [ ] Predictive forecasting for revenue
- [ ] Competitive benchmarking module

## 📦 Project Structure

**Recommended directory name**: `ott_analytics_dashboard`

```
ott_analytics_dashboard/
├── main.py                 # Main application (144 lines)
├── README.md               # This documentation
├── requirements.txt        # Python dependencies
├── content_library.csv     # Content performance data (8 titles)
├── subscribers.csv         # User demographics (8 users)
└── financials.csv          # Revenue/cost data (6 months)
```

## 💡 Usage Tips

### For Data Analysts
- Start with option `1` to inspect raw data
- Use option `4` to identify quality-viewership patterns
- Option `5` provides financial KPI dashboard

### For Content Strategists
- Option `2` reveals genre demand
- Option `4` shows rating impact on viewership
- Compare with industry benchmarks

### For Marketing Teams
- Option `3` guides pricing strategy
- Option `6` defines target demographics
- Option `7` informs regional campaigns

### For Finance Teams
- Option `5` is your primary revenue dashboard
- Track month-over-month growth rates
- Monitor cost-to-revenue ratios

## 📄 License

This project is open-source and available for educational and commercial purposes.

## 👤 Author

Created as a Python data analytics demonstration showcasing OTT platform business intelligence capabilities.

---

## 🏆 Why This Project Stands Out

✨ **Industry-Relevant**: Addresses real OTT platform analytics needs  
✨ **Advanced Visualizations**: Donut charts, annotations, multi-line plots  
✨ **Business Intelligence**: Actionable insights, not just charts  
✨ **Professional Code**: Modular, styled, documented  
✨ **Portfolio-Ready**: Demonstrates data science & business acumen  

---

**Start Analyzing Your Streaming Data Today! 📺📊**

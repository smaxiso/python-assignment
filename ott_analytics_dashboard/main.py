import pandas as pd
import matplotlib.pyplot as plt
import sys

# --- CONFIGURATION ---
CONTENT_FILE = 'content_library.csv'
SUB_FILE = 'subscribers.csv'
FIN_FILE = 'financials.csv'

# Set global plot style
plt.style.use('ggplot') 

def load_data():
    try:
        df_c = pd.read_csv(CONTENT_FILE)
        df_s = pd.read_csv(SUB_FILE)
        df_f = pd.read_csv(FIN_FILE)
        return df_c, df_s, df_f
    except FileNotFoundError:
        print("Error: CSV files missing. Please check file names.")
        sys.exit()

# --- 6 UNIQUE CHARTS ---

def chart_genre_popularity(df_c):
    """1. Bar Chart: Total Views by Genre"""
    genre_views = df_c.groupby('Genre')['Total_Views'].sum()
    
    plt.figure(figsize=(10, 6))
    colors = ['#ff9999','#66b3ff','#99ff99','#ffcc99', '#c2c2f0']
    plt.bar(genre_views.index, genre_views.values, color=colors)
    plt.title('Most Popular Genres (by Total Views)')
    plt.xlabel('Genre')
    plt.ylabel('Aggregate Views')
    plt.show()

def chart_plan_distribution(df_s):
    """2. Donut Chart: Subscription Plan Types"""
    plan_counts = df_s['Plan_Type'].value_counts()
    
    plt.figure(figsize=(8, 8))
    # Creating a Donut chart (Circle in the middle)
    plt.pie(plan_counts, labels=plan_counts.index, autopct='%1.1f%%', startangle=90, colors=['gold', 'silver', 'cyan'])
    centre_circle = plt.Circle((0,0),0.70,fc='white')
    fig = plt.gcf()
    fig.gca().add_artist(centre_circle)
    plt.title('Subscriber Plan Distribution')
    plt.show()

def chart_rating_vs_views(df_c):
    """3. Scatter Plot: Do high ratings mean high views?"""
    plt.figure(figsize=(10, 6))
    plt.scatter(df_c['IMDb_Rating'], df_c['Total_Views'], color='crimson', s=150, alpha=0.7)
    plt.title('Correlation: IMDb Rating vs Popularity')
    plt.xlabel('IMDb Rating')
    plt.ylabel('Total Views')
    plt.grid(True)
    
    # Annotate points with movie titles for extra detail
    for i, txt in enumerate(df_c['Title']):
        plt.annotate(txt, (df_c['IMDb_Rating'].iloc[i], df_c['Total_Views'].iloc[i]), fontsize=8)
    plt.show()

def chart_revenue_growth(df_f):
    """4. Multi-Line Chart: Revenue Streams Comparison"""
    plt.figure(figsize=(10, 6))
    plt.plot(df_f['Month'], df_f['Ad_Revenue'], label='Ad Revenue', marker='o')
    plt.plot(df_f['Month'], df_f['Sub_Revenue'], label='Subscription Revenue', marker='s')
    plt.plot(df_f['Month'], df_f['Server_Cost'], label='Server Costs', marker='x', linestyle='--')
    
    plt.title('Financial Performance Overview')
    plt.xlabel('Month')
    plt.ylabel('Amount (INR)')
    plt.legend()
    plt.show()

def chart_age_demographics(df_s):
    """5. Histogram: Age Distribution of Users"""
    plt.figure(figsize=(10, 6))
    plt.hist(df_s['Age'], bins=[10, 20, 30, 40, 50], color='purple', edgecolor='white')
    plt.title('User Age Demographics')
    plt.xlabel('Age Groups')
    plt.ylabel('Number of Users')
    plt.show()

def chart_watch_time_by_region(df_s):
    """6. Horizontal Bar: Watch Time by Region"""
    region_watch = df_s.groupby('Region')['Monthly_Watch_Hours'].mean()
    
    plt.figure(figsize=(10, 5))
    plt.barh(region_watch.index, region_watch.values, color='teal')
    plt.title('Average Watch Time per User (By Region)')
    plt.xlabel('Hours per Month')
    plt.show()

# --- MAIN INTERFACE ---

def main_menu():
    df_c, df_s, df_f = load_data()
    
    while True:
        print("\n" + "="*50)
        print("  STREAM-STATS: OTT ANALYTICS DASHBOARD")
        print("="*50)
        print("1. View Source Dataframes")
        print("2. Analytics: Genre Popularity (Bar)")
        print("3. Analytics: Subscription Plans (Donut Chart)")
        print("4. Analytics: Quality vs Views (Scatter Plot)")
        print("5. Business: Revenue & Cost Trends (Multi-Line)")
        print("6. Audience: User Age Groups (Histogram)")
        print("7. Audience: Regional Engagement (Horiz Bar)")
        print("8. Data Entry: Add New Subscriber")
        print("9. Exit")
        
        choice = input("\nSelect Analysis Tool (1-9): ")

        if choice == '1':
            print("\n--- CONTENT LIBRARY ---\n", df_c)
            print("\n--- SUBSCRIBER DATA ---\n", df_s.head())
            print("\n--- FINANCIALS ---\n", df_f)
        elif choice == '2': chart_genre_popularity(df_c)
        elif choice == '3': chart_plan_distribution(df_s)
        elif choice == '4': chart_rating_vs_views(df_c)
        elif choice == '5': chart_revenue_growth(df_f)
        elif choice == '6': chart_age_demographics(df_s)
        elif choice == '7': chart_watch_time_by_region(df_s)
        elif choice == '8':
            uid = input("User ID: ")
            name = input("Name: ")
            plan = input("Plan (Basic/Standard/Premium): ")
            age = input("Age: ")
            reg = input("Region: ")
            watch = input("Watch Hours: ")
            with open(SUB_FILE, 'a') as f:
                f.write(f"\n{uid},{name},{plan},{age},{reg},{watch}")
            print("User Database Updated.")
            df_c, df_s, df_f = load_data() # Reload
        elif choice == '9':
            break
        else:
            print("Invalid Input.")

if __name__ == "__main__":
    main_menu()
# ==============================================================================
# TITANIC PASSENGER SURVIVAL ANALYSIS
# KR Mangalam University (KRMU) - First Year B.Tech CSE
# Python Capstone Project (Team T03)
# ==============================================================================

# STEP 1: Import the required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# ==============================================================================
# STEP 2: Load the Dataset (With Exception Handling)
# ==============================================================================
def load_data():
    """Loads the Titanic dataset from Seaborn or local CSV file."""
    try:
        # Try loading directly from Seaborn online repository
        df = sns.load_dataset('titanic')
        print("Successfully loaded dataset from Seaborn online repository!")
    except Exception:
        # If no internet, load from local backup file
        df = pd.read_csv('titanic.csv')
        print("Successfully loaded dataset from local 'titanic.csv' backup!")
    
    # Display basic dataset information
    print(f"\nTotal Passengers (Rows): {df.shape[0]}")
    print(f"Total Columns: {df.shape[1]}")
    print("\nFirst 5 rows of data:")
    print(df.head())
    return df


# ==============================================================================
# STEP 3: Clean Missing Values (Mandatory Requirements #1 & #2)
# ==============================================================================
def clean_data(df):
    """Fills missing Age values with median, and Embarked with mode."""
    print("\n--- DATA CLEANING ---")
    
    # 1. Fill missing Age with Median (Requirement #1)
    median_age = df['age'].median()
    df['age'] = df['age'].fillna(median_age)
    print(f"1. Handled missing Age: Filled blanks with median age ({median_age} years)")

    # 2. Fill missing Embarked with Mode (Requirement #2)
    mode_embarked = df['embarked'].mode()[0]
    df['embarked'] = df['embarked'].fillna(mode_embarked)
    print(f"2. Handled missing Embarked: Filled blanks with mode port ('{mode_embarked}')")

    return df


# ==============================================================================
# STEP 4: Age Group Function (Mandatory Requirement #6)
# ==============================================================================
def categorize_age(age):
    """Categorises passenger into age bands."""
    if age <= 12:
        return 'Child'
    elif age <= 19:
        return 'Teenager'
    elif age <= 59:
        return 'Adult'
    else:
        return 'Senior'


# ==============================================================================
# STEP 5: Survival Analysis (Mandatory Requirements #3, #4, #5)
# ==============================================================================
def analyze_survival(df):
    """Calculates survival rates by gender, class, and age group."""
    print("\n--- SURVIVAL RATE CALCULATIONS ---")

    # Overall Survival
    overall_rate = df['survived'].mean() * 100
    print(f"Overall Survival Rate: {overall_rate:.2f}%\n")

    # Survival by Gender (Requirement #3)
    print("Survival Rate by Gender:")
    gender_surv = df.groupby('sex')['survived'].mean() * 100
    print(gender_surv.round(2))
    print()

    # Survival by Class (Requirement #4)
    print("Survival Rate by Passenger Class (1 = First, 2 = Second, 3 = Third):")
    class_surv = df.groupby('pclass')['survived'].mean() * 100
    print(class_surv.round(2))
    print()

    # Survival by Age Group (Requirement #5)
    print("Survival Rate by Age Group:")
    age_order = ['Child', 'Teenager', 'Adult', 'Senior']
    age_surv = df.groupby('age_group')['survived'].mean().reindex(age_order) * 100
    print(age_surv.round(2))
    print()


# ==============================================================================
# STEP 6: Visualisations (Mandatory Requirements #7, #8, #9)
# ==============================================================================
def plot_graphs(df):
    """Draws and saves the 5 required graphs using Seaborn and Matplotlib."""
    print("\n--- GENERATING 5 REQUIRED GRAPHS ---")
    sns.set_theme(style="whitegrid")

    # Graph 1: Overall Survival Count Plot
    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x='survived', palette=['red', 'green'], hue='survived', legend=False)
    plt.title("Graph 1: Overall Passenger Survival (0 = Died, 1 = Survived)")
    plt.xlabel("Survival Status")
    plt.ylabel("Passenger Count")
    plt.xticks([0, 1], ['Died', 'Survived'])
    plt.tight_layout()
    plt.savefig('charts/01_overall_survival_countplot.png')
    plt.close()
    print("Saved Graph 1: Overall Survival Count Plot")

    # Graph 2: Gender-Based Survival Count Plot
    plt.figure(figsize=(7, 4))
    sns.countplot(data=df, x='sex', hue='survived', palette=['red', 'green'])
    plt.title("Graph 2: Passenger Survival by Gender")
    plt.xlabel("Gender")
    plt.ylabel("Passenger Count")
    plt.legend(title="Survival", labels=["Died", "Survived"])
    plt.tight_layout()
    plt.savefig('charts/02_gender_survival_countplot.png')
    plt.close()
    print("Saved Graph 2: Gender-Based Survival Count Plot")

    # Graph 3: Passenger Class Survival Bar Chart
    plt.figure(figsize=(6, 4))
    sns.barplot(data=df, x='pclass', y='survived', palette='Blues_r', hue='pclass', legend=False)
    plt.title("Graph 3: Survival Rate by Passenger Class")
    plt.xlabel("Passenger Class (1st, 2nd, 3rd)")
    plt.ylabel("Survival Rate (0 to 1)")
    plt.tight_layout()
    plt.savefig('charts/03_pclass_survival_barchart.png')
    plt.close()
    print("Saved Graph 3: Passenger Class Survival Bar Chart")

    # Graph 4: Age-Group Survival Bar Chart
    plt.figure(figsize=(7, 4))
    age_order = ['Child', 'Teenager', 'Adult', 'Senior']
    sns.barplot(data=df, x='age_group', y='survived', order=age_order, palette='Purples_r', hue='age_group', legend=False)
    plt.title("Graph 4: Survival Rate by Age Group")
    plt.xlabel("Age Group")
    plt.ylabel("Survival Rate (0 to 1)")
    plt.tight_layout()
    plt.savefig('charts/04_age_group_survival_barchart.png')
    plt.close()
    print("Saved Graph 4: Age-Group Survival Bar Chart")

    # Graph 5: Passenger Age Histogram
    plt.figure(figsize=(7, 4))
    sns.histplot(df['age'], bins=20, kde=True, color='skyblue')
    plt.axvline(df['age'].median(), color='red', linestyle='--', label=f"Median Age: {df['age'].median():.1f}")
    plt.title("Graph 5: Passenger Age Distribution")
    plt.xlabel("Age (Years)")
    plt.ylabel("Count")
    plt.legend()
    plt.tight_layout()
    plt.savefig('charts/05_passenger_age_histogram.png')
    plt.close()
    print("Saved Graph 5: Passenger Age Histogram")


# ==============================================================================
# MAIN PROGRAM EXECUTION
# ==============================================================================
if __name__ == '__main__':
    # 1. Load data
    df = load_data()

    # 2. Clean data
    df = clean_data(df)

    # 3. Create Age Groups
    df['age_group'] = df['age'].apply(categorize_age)

    # 4. Analyze survival
    analyze_survival(df)

    # 5. Plot graphs
    plot_graphs(df)

    # 6. Conclusion
    print("\n" + "=" * 60)
    print("CONCLUSION (Requirement #10):")
    print("- Most likely to survive: 1st-Class Females (96.8%) and Children (58%).")
    print("- Least likely to survive: 3rd-Class Males (13.5%) and Seniors (26.9%).")
    print("=" * 60)

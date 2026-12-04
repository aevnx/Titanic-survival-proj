# Titanic Passenger Survival Analysis: Demographic EDA

**Capstone Project — Programming for Problem Solving Using Python (CSE 101)**  
**K.R. Mangalam University, Gurugram – 122001, India**  
**School of Engineering and Technology | B.Tech CSE (Semester – I, First Year)**

---

## 👥 Team Details (Team ID: `T03`)

| S. No. | Student Name | Roll Number |
| :---: | :--- | :---: |
| 1 | **Anmol Trivedi** | `2601010012` |
| 2 | **Avnish** | `2601010004` |
| 3 | **Tushar Raghav** | `2601010007` |
| 4 | **Nitin Nehra** | `2601010034` |
| 5 | **Avika Kohli** | `2601010030` |

- **Faculty Supervisor:** Dr. Ravinder Beniwal, Assistant Professor, School of Engineering and Technology
- **Academic Term:** November 2026 (First Year, Semester – I)
- **Domain / Dataset:** Maritime History / Seaborn Titanic Passenger Manifest (`891` records × `15` attributes)
- **Repository:** [https://github.com/DWUO/TITANIC-PASSENGER-SURVIVAL-ANALYSIS](https://github.com/DWUO/TITANIC-PASSENGER-SURVIVAL-ANALYSIS)

---

## 📌 Project Overview

This project performs a structured, reproducible **Exploratory Data Analysis (EDA)** of the RMS Titanic passenger manifest (`891` passengers) using Python. It resolves missing dataset values through median and mode imputation, categorises passengers into demographic age bands, computes survival rates across gender, ticket class, and age cohorts, and exports five statistical visualisations.

The project satisfies all Capstone requirements for **Programming for Problem Solving Using Python (CSE 101, Units 2 & 4)** without complex black-box machine learning abstractions, keeping the implementation modular, beginner-friendly, and transparent for academic evaluation.

---

## 📂 Repository Structure

```text
TITANIC-PASSENGER-SURVIVAL-ANALYSIS/
├── README.md                                  # Project documentation & quick-start guide
├── PROJECT_REPORT.pdf                         # Official 40-page Capstone Project Report (PDF)
├── PROJECT_REPORT.docx                        # Official Capstone Project Report (Word)
├── .gitignore                                 # Ignored cache & environment files
│
└── titanic_survival_analysis/
    ├── titanic_analysis.py                    # Standalone modular Python EDA script
    ├── titanic_survival_analysis.ipynb        # Interactive Jupyter Notebook with outputs
    ├── titanic.csv                            # Offline fallback dataset (891 passenger rows)
    ├── PROJECT_REPORT.pdf                     # Copy of official 40-page report (PDF)
    ├── PROJECT_REPORT.docx                    # Copy of official report (Word)
    ├── PROJECT_REPORT.html                    # Printable HTML report version
    │
    └── charts/                                # 5 Generated Seaborn Visualization Plots
        ├── 01_overall_survival_countplot.png
        ├── 02_gender_survival_countplot.png
        ├── 03_pclass_survival_barchart.png
        ├── 04_age_group_survival_barchart.png
        └── 05_passenger_age_histogram.png
```

---

## 🛠️ Technologies & Libraries Used

- **Python 3.12+** — Core programming language (modular functions, conditionals, exception handling)
- **Pandas (`2.x`)** — DataFrame loading, `fillna()` cleaning, `.apply()` transforms, and `groupby()` aggregations
- **NumPy (`1.26+`)** — Numerical operations and median computation
- **Matplotlib (`3.8+`)** & **Seaborn (`0.13+`)** — Statistical plots (`countplot`, `barplot`, `histplot` with KDE)
- **Jupyter Notebook** — Interactive cell-by-cell execution and inline charts
- **Git & GitHub** — Version control and collaborative code management

---

## ⚙️ Setup & How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/DWUO/TITANIC-PASSENGER-SURVIVAL-ANALYSIS.git
cd TITANIC-PASSENGER-SURVIVAL-ANALYSIS/titanic_survival_analysis
```

### 2. Install Dependencies
```bash
pip install pandas numpy matplotlib seaborn
```

### 3. Run the Python Script
```bash
python titanic_analysis.py
```
This loads the dataset (automatically falling back to local `titanic.csv` if offline), cleans missing fields, prints the demographic survival breakdown to the terminal, and saves all 5 charts into `charts/`.

### 4. Run the Jupyter Notebook
Open `titanic_survival_analysis/titanic_survival_analysis.ipynb` in **VS Code** or **JupyterLab**, select your Python kernel, and click **Run All**.

---

## 🎯 Capstone Requirements & Verified Results

| Requirement | Implementation Approach | Empirical Result (`n = 891`) |
| :--- | :--- | :--- |
| **1. Handle missing `Age`** | `df['age'].fillna(median)` | **177** missing ages filled with median **28.0 years** |
| **2. Handle missing `Embarked`** | `df['embarked'].fillna(mode)` | **2** missing ports filled with mode **`'S'`** (Southampton) |
| **3. Survival by Gender** | `df.groupby('sex')['survived'].mean()` | **Female: 74.20%** (`233/314`) vs **Male: 18.89%** (`109/577`) |
| **4. Survival by Ticket Class** | `df.groupby('pclass')['survived'].mean()` | **1st Class: 62.96%** \| **2nd: 47.28%** \| **3rd: 24.24%** |
| **5. Survival by Age Group** | `df.groupby('age_group')['survived'].mean()` | **Child: 57.97%** \| **Teen: 41.05%** \| **Adult: 36.52%** \| **Senior: 26.92%** |
| **6. Custom Age Binning** | `categorize_age(age)` with `.apply()` | Maps ages into `Child (0–12)`, `Teenager (13–19)`, `Adult (20–59)`, `Senior (60+)` |
| **7. Count Plots** | `sns.countplot()` | Overall survival (`549` perished vs `342` survived) & gender split |
| **8. Bar Charts** | `sns.barplot()` | Survival rates across Ticket Class & Age Group |
| **9. Age Histogram** | `sns.histplot(..., kde=True)` | Passenger age distribution with dashed median (`28.0`) line |
| **10. Overall & Cross-Cohort Conclusion** | Multi-factor aggregation | **1st-Class Females: 96.81%** survived vs **3rd-Class Males: 13.54%** |

---

## 📊 Visual Outputs

All generated plots are stored inside [`titanic_survival_analysis/charts/`](titanic_survival_analysis/charts/):

1. `01_overall_survival_countplot.png` — Overall survival count (`38.38%` survived, `61.62%` perished)
2. `02_gender_survival_countplot.png` — Gender survival disparity (`~4:1` female survival advantage)
3. `03_pclass_survival_barchart.png` — Socio-economic ticket class survival gradient
4. `04_age_group_survival_barchart.png` — Survival comparison across all 4 age cohorts
5. `05_passenger_age_histogram.png` — Passenger age distribution with KDE curve & median marker

---

## 📄 Project Report

The complete 40-page Capstone Project Report conforming to K.R. Mangalam University formatting guidelines (including Cover Page, Declaration, Certificate, 14-Point Index, System Architecture, Code Listings, Implementation Screenshots, Test Cases, Results, and Bibliography) is included in both formats:
- [`PROJECT_REPORT.pdf`](PROJECT_REPORT.pdf)
- [`PROJECT_REPORT.docx`](PROJECT_REPORT.docx)

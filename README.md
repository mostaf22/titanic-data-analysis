# 🚢 Titanic Survival Analysis — Excel & Python

This repository presents a complete and professional analysis of the **Titanic dataset**, conducted using two analytical approaches:

✅ **Microsoft Excel** (Pivot Tables, Charts, Dashboard)  
✅ **Python** (Pandas, Seaborn, Matplotlib)

The goal is to uncover the key demographic, social, and economic factors that influenced passenger survival.

---

# 📂 Project Structure

The repository is divided into two primary components:

---

## **1. Excel_Analysis/**
Includes all work performed in **Microsoft Excel**, featuring:

- Pivot Tables  
- Pivot Charts  
- Slicers  
- Interactive Dashboard  

This section demonstrates rapid and visual data exploration.

---

## **2. Python_Analysis/**
Contains the full **Jupyter Notebook (`.ipynb`)** with code and visualizations.

- Data Cleaning  
- Feature Engineering  
- Exploratory Data Analysis (EDA)  
- Data Visualization  

This section showcases reproducible programmatic analysis.

---

# 📈 KPIs Analyzed (8 Core Metrics)

The analysis covers **eight major factors** affecting survival:

1. **Survival Rate by Gender**  
2. **Survival Rate by Passenger Class (Pclass)**  
3. **Survival Rate by Gender + Class**  
4. **Survival Rate by Age Group**  
5. **Survival Rate by Ticket Fare Group**  
6. **Survival Rate by Deck (Engineered Feature)**  
7. **Survival Rate by Family Size (Engineered Feature)**  
8. **Survival Rate by Embarked Port**

These metrics reveal the strongest predictors in the dataset.

---

# 🧹 Data Cleaning (Python)

To ensure accurate results:

### ✅ Age  
177 missing values imputed using **median age grouped by Sex & Pclass**  
→ More precise than using the global median.

### ✅ Embarked  
Missing values replaced with the **mode ("S")**.

### ✅ Cabin  
Kept as-is due to 75% missing values and later used for feature engineering.

---

# 🏗️ Feature Engineering

New features were added to extract deeper insights:

- **Deck:** Extracted from Cabin (missing → "U")  
- **FamilySize:** `SibSp + Parch + 1`  
- **IsAlone:** Boolean flag based on FamilySize  
- **AgeGroup:** Categorized using `pd.cut()`  
- **FareGroup:** Quartile-based categories using `pd.qcut()`

---

# 📊 Key Findings

### ✅ **1. Gender Is the Strongest Predictor**
- Female survival: **~74%**  
- Male survival: **~19%**

A clear reflection of the “women and children first” policy.

---

### ✅ **2. Passenger Class (Pclass)**
- 1st Class: **63% survival**  
- 2nd Class: **47% survival**  
- 3rd Class: **24% survival**  

Economic status heavily influenced survival.

---

### ✅ **3. Gender × Class (Most Important Insight)**

| Group | Survival Rate |
|-------|---------------|
| **1st Class Female** | ✅ 97% |
| **3rd Class Female** | 50% |
| **1st Class Male** | 37% |
| **3rd Class Male** | ❌ 14% |

This is the most significant relationship in the dataset.

---

### ✅ **4. Age Group**
- Children (0–12): **highest survival (~60%)**  
- Adults (18–40): lower survival  

---

### ✅ **5. Family Size**
- Best survival: **Small families (2–4 people)**  
- Worst survival: Traveling **alone** or **large families (>5)**

---

### ✅ **6. Deck**
Higher decks (B, D, E) → higher survival.  
“U” (unknown deck) → only **~30%**, matched with 3rd-class passengers.

---

### ✅ **7. Fare Group**
Higher ticket fares correspond to higher survival — a direct link to socioeconomic class.

---

### ✅ **8. Embarked Port**
Port **C (Cherbourg)** had the highest survival due to many 1st-class passengers.

---

# 🧠 Executive Insight

**Survival was not random.**  
It followed a predictable hierarchy based primarily on:

1. **Gender (Female)**  
2. **Class (Pclass)**  
3. **Age (Children)**  

These three features almost entirely determine survival probability.

---

# 🔧 Tools & Skills Demonstrated

- Python (Pandas, Seaborn, Matplotlib)  
- Excel (Dashboard + Slicers)  
- Data Cleaning  
- Feature Engineering  
- Exploratory Data Analysis  
- Statistical Interpretation  
- Building actionable insights  

---

# 🔮 Future Work

### **1. Advanced Feature Engineering**
Extract **Title** from Name (Mr., Miss, Master…) to enhance insights and modeling accuracy.

---

### **2. Statistical Hypothesis Testing**
Use tests such as **Chi-Squared** to validate that survival differences (e.g., gender, class) are statistically significant.

---

### **3. Machine Learning Model**
Train algorithms like:

- Logistic Regression  
- Random Forest  
- XGBoost  

Goal: predict the survival of new passengers.

---

### **4. Interactive Python Dashboard**
Recreate Excel’s interactivity using:

- Plotly  
- Dash  
- Streamlit  

To build a web-based analytical dashboard.

---

# ✅ Project Completed  
Feel free to explore the Excel dashboard and Python notebook to dive deeper into the analysis.  

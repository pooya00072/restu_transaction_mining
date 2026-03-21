# 🍔 Restaurant Transaction Data Generator & Analysis

## 📌 Overview

This project generates realistic synthetic restaurant transaction data and performs data science analysis on it, including exploratory data analysis (EDA) and association rule mining.

The goal is to simulate real-world ordering behavior and extract meaningful insights such as item correlations and purchasing patterns.

---

## ⚙️ Features

### 🧾 Data Generation

* Synthetic restaurant transactions with:

  * Menu items (categorized: burger, pizza, drink, etc.)
  * Realistic pricing
  * Randomized but structured customer behavior
* Correlated item combinations (e.g., burger + fries + cola)
* Time-based realism:

  * Opening hours: 08:00 → 01:00
  * Lunch & dinner spikes
  * Weekend vs weekday weighting
* Unique 6-digit transaction IDs

---

### 📊 Data Analysis

#### Exploratory Data Analysis (EDA)

* Orders by hour and day
* Revenue trends
* Basket size distribution
* Item frequency analysis
* Heatmaps (day vs hour)

#### Association Rule Mining

* FP-Growth algorithm
* Frequent itemsets extraction
* Association rules using:

  * Support
  * Confidence
  * Lift
* Cleaned and deduplicated rule outputs

---

## 📁 Project Structure

```
data-generator/
│
├── data/
│   ├── transactions.csv
│   └── menu.csv
│
├── notebooks/
│   ├── 01_eda.ipynb
│   └── 02_association_rules.ipynb
│
├── src/
│   ├── data_io.py
│   ├── features.py
│   └── viz.py
│
├── outputs/
│   ├── frequent_itemsets.csv
│   └── association_rules.csv
│
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/data-generator.git
cd data-generator
```

### 2. Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

### Run Analysis

Open notebooks:

```bash
jupyter notebook
```

Then run:

* `01_eda.ipynb`
* `02_association_rules.ipynb`

---

## 📈 Example Insights

* Strong association between **burger → fries**
* High lift values for combo meals
* Peak ordering times during lunch and dinner
* Increased activity on weekends

---

## 🧠 Key Concepts

* Market Basket Analysis
* FP-Growth Algorithm
* Feature Engineering
* Synthetic Data Simulation
* Time-based Behavioral Modeling

---

## 🛠 Tech Stack

* Python
* Pandas
* Matplotlib / Seaborn
* mlxtend (FP-Growth)
* Jupyter Notebook

---

## 📌 Future Improvements

* Customer segmentation (clustering)
* Demand forecasting
* Recommendation system
* Real-time simulation

---

## 👤 Author

Pooya Bamdad Roshan

---

## ⭐ If you found this useful, consider giving it a star!


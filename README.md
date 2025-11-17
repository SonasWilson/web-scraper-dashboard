# 📘 Product Price Scraper & Interactive Data Dashboard

A professional Python project that **scrapes product data**, cleans it, and generates an **interactive dashboard** for price and rating analysis.  
Built using **BeautifulSoup, Requests, Pandas, and Plotly**.

This project is designed for:
- Freelance clients needing automated data collection
- Employers looking for Python + data skills
- Demonstrating end-to-end workflow (scraping → cleaning → visualization)

---

## 🚀 Features

### 🔍 **1. Web Scraping**
- Scrapes product titles, prices, and ratings from a public demo website  
- Handles HTML parsing  
- Cleans and exports data into CSV

### 🧹 **2. Data Cleaning**
- Removes invalid characters  
- Converts prices to numeric values  
- Normalizes text fields  
- Saves clean dataset under `/data/products.csv`

### 📊 **3. Interactive Dashboard**
- Built with Plotly  
- Price distribution histogram  
- Rating frequency bar chart  
- Helps identify pricing trends and product patterns

### 📓 **4. Jupyter Notebook Analysis**
- Exploratory data analysis  
- Summary statistics  
- Custom visualizations  

---

## 🛠 Tech Stack

| Category | Tools |
|---------|-------|
| Scraping | BeautifulSoup, Requests |
| Data | Pandas, CSV |
| Visualization | Plotly, Matplotlib |
| Environment | Python 3.x, Jupyter Notebook |

---

## 📁 Project Structure

web-scraper-dashboard/
│
├── dashboard/
│ ├── dashboard.py # Plotly dashboard
│
├── scraper/
│ ├── scraper.py # Main scraping script
│
├── data/
│ └── products.csv # Generated output
|
├── notebooks/
│ └── analysis.ipynb # Jupyter analysis notebook
│
├── requirements.txt
└── README.md


---

## ▶️ Getting Started

### **1. Install Dependencies**
pip install -r requirements.txt



### **2. Run the Scraper**
python scraper/scraper.py

This creates the file: data/products.csv


---

### **3. Run the Dashboard**
python dashboard/dashboard.py



This displays interactive visualizations in your browser or Python environment.

---

## 📊 Example Visuals

> Add your screenshots here after running the dashboard.

assets/
├── price_distribution.png
├── rating_distribution.png


Recommended images:
- Histogram of book prices  
- Bar chart of rating counts  
- Terminal output from scraping  

---

## 🧠 How It Works (High-Level Overview)

### ✔ Step 1 — HTTP Request  
The scraper fetches HTML pages from a demo website.

### ✔ Step 2 — HTML Parsing  
BeautifulSoup extracts product names, prices, and ratings.

### ✔ Step 3 — Data Cleaning  
Handles bad characters (such as encoding issues) and normalizes price values.

### ✔ Step 4 — Storage  
The cleaned dataset is saved into **CSV format** for further processing.

### ✔ Step 5 — Visualization  
The dashboard script loads the CSV and creates interactive Plotly charts.

---

## 📌 Use Cases

This project can be adapted for:

- E-commerce monitoring  
- Price comparison  
- Automated research tools  
- Data collection for ML models  
- Business intelligence dashboards  
- Academic or portfolio projects  



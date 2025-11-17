

```markdown
# 📘 Product Price Scraper & Interactive Data Dashboard

A professional Python project that **scrapes product data**, cleans it, and generates an **interactive dashboard** for price and rating analysis.  
Built using **BeautifulSoup, Requests, Pandas, and Plotly**.

This project is designed for:
- Freelance clients needing automated data collection
- Employers looking for Python + data skills
- Demonstrating end-to-end workflow (scraping → cleaning → visualization)

---

## 🚀 Features

### 🔍 Web Scraping
- Scrapes product titles, prices, and ratings from a public demo website  
- Handles HTML parsing  
- Cleans and exports data into CSV

### 🧹 Data Cleaning
- Removes invalid characters  
- Converts prices to numeric values  
- Normalizes text fields  
- Saves clean dataset under `/data/products.csv`

### 📊 Interactive Dashboard
- Built with Plotly  
- Price distribution histogram  
- Rating frequency bar chart  
- Helps identify pricing trends and product patterns

### 📓 Jupyter Notebook Analysis
- Exploratory data analysis  
- Summary statistics  
- Custom visualizations  

---

## 🛠 Tech Stack

| Category     | Tools                      |
|-------------|----------------------------|
| Scraping    | BeautifulSoup, Requests    |
| Data        | Pandas, CSV                |
| Visualization | Plotly, Matplotlib       |
| Environment | Python 3.x, Jupyter Notebook |

---

## 📁 Project Structure

```

web-scraper-dashboard/
│
├── dashboard/
│   └── dashboard.py          # Plotly dashboard
├── scraper/
│   └── scraper.py            # Main scraping script
├── data/
│   └── products.csv          # Generated output
├── notebooks/
│   └── analysis.ipynb        # Jupyter analysis notebook
├── requirements.txt
└── README.md

````

---

## ▶️ Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
````

### 2. Run the Scraper

```bash
python scraper/scraper.py
```

This creates the file: `data/products.csv`

### 3. Run the Dashboard

```bash
python dashboard/dashboard.py
```

This displays interactive visualizations in your browser or Python environment.

---

## 📊 Example Visuals

> Add screenshots after running the dashboard.

```
assets/
├── price_distribution.png
├── rating_distribution.png
```

Recommended images:

* Histogram of product prices
* Bar chart of rating counts
* Terminal output from scraping

---

## 🧠 How It Works (High-Level Overview)

1. **HTTP Request** – The scraper fetches HTML pages from a demo website.
2. **HTML Parsing** – BeautifulSoup extracts product names, prices, and ratings.
3. **Data Cleaning** – Handles encoding issues and normalizes price values.
4. **Storage** – Saves the cleaned dataset as CSV.
5. **Visualization** – Dashboard loads CSV and generates interactive Plotly charts.

---

## 📌 Use Cases

This project can be adapted for:

* E-commerce monitoring
* Price comparison
* Automated research tools
* Data collection for ML models
* Business intelligence dashboards
* Academic or portfolio projects

```


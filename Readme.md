# 📊 Multi-Product Price Tracker (Python)

A Python-based web scraping project that tracks prices of multiple products from a paginated e-commerce listing and stores price history with timestamps.

This project focuses on clean scraping logic, error handling, and data storage rather than bypassing protections on real commercial websites.

---

## 🚀 Features
- Scrapes multiple products across paginated pages
- Extracts product names and prices
- Adds timestamps to each scrape
- Stores price history in CSV format
- Handles request failures gracefully
- Shows scraping progress using tqdm

---

## 🛠 Tech Stack
- Python
- Requests
- BeautifulSoup
- tqdm
- CSV
- datetime

---

## 📂 Project Structure
price-tracker/
├── price_tracker.py
├── requirements.txt
├── README.md
└── .gitignore


---

## ⚙️ How It Works
1. Iterates through paginated listing pages
2. Extracts product details (name & price)
3. Attaches the current timestamp
4. Appends data to a CSV file for historical tracking

Each script run records a new snapshot of prices.

---

## 📌 Notes
- This project uses a **public demo website designed specifically for web scraping practice**
- No real commercial websites are targeted
- The logic can be adapted for:
  - Single-product price tracking
  - Scheduled execution (hourly/daily)
  - Further data analysis

---

## 👤 Author
Akshaya Sen

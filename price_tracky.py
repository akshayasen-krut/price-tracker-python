import requests
from bs4 import BeautifulSoup
import os
import csv
from datetime import datetime
from tqdm import tqdm
import time

data = []
        
URL = "https://books.toscrape.com/catalogue/page-{}.html"
for page in tqdm(range(1,51), desc="Fetching pages.. "):
    URL = f"https://books.toscrape.com/catalogue/page-{page}.html"
    
    try:
     r = requests.get(URL)
     r.raise_for_status()
    except requests.exceptions.RequestException as e:
       print(f"Skipping page {page}, due to errors : {e}")
       continue
    
    Soup = BeautifulSoup(r.content, "html.parser")
    
    


    All_books = Soup.find("ol", class_="row")
    Info_books = All_books.find_all("li")

    for book in Info_books:
      name = book.find("img")["alt"]
      price = book.find("p", class_ = "price_color")
      price = price.get_text(strip=True)
      Waqt = datetime.now().strftime('%d %b %Y  %H:%M:%S')

      if name and price:
       data.append([name, price, Waqt])
    
    time.sleep(3)

FILENAME = "price_trackky.csv"

existance = os.path.exists(FILENAME)

with open(FILENAME, mode="a", encoding="utf-8", newline="") as f:
    writer=csv.writer(f)

    if not existance:
     writer.writerow(["Book", "Price", "Time"])
    writer.writerows(data)
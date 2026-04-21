import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
import re

# Step 1: Scrape multiple pages
data = []

for page in range(1, 6):  # first 5 pages
    url = f"http://books.toscrape.com/catalogue/page-{page}.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find("p", class_="instock availability").text.strip()
        rating = book.find("p")["class"][1]

        data.append([title, price, availability, rating])

print("✅ Data Scraped Successfully!")

# Step 2: Create DataFrame
df = pd.DataFrame(data, columns=["Title", "Price", "Availability", "Rating"])

# Step 3: Data Cleaning (FIXED)

# Remove any non-numeric characters (like Â£)
df["Price"] = df["Price"].apply(lambda x: re.sub(r"[^\d.]", "", x))
df["Price"] = df["Price"].astype(float)

# Convert rating text to numbers
rating_map = {"One":1, "Two":2, "Three":3, "Four":4, "Five":5}
df["Rating"] = df["Rating"].map(rating_map)

# Step 4: Save CSV
df.to_csv("books_data.csv", index=False)
print("✅ CSV Saved!")

# Step 5: Analysis
print("\n🔝 Top 5 Expensive Books:")
print(df.sort_values(by="Price", ascending=False).head())

print("\n📊 Rating Distribution:")
print(df["Rating"].value_counts())

# Step 6: Visualization

# Price Distribution
plt.figure()
df["Price"].plot(kind='hist')
plt.title("Book Price Distribution")
plt.xlabel("Price")
plt.ylabel("Count")
plt.savefig("price_distribution.png")
plt.show()

# Rating Distribution
plt.figure()
df["Rating"].value_counts().sort_index().plot(kind='bar')
plt.title("Book Ratings Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.savefig("rating_distribution.png")
plt.show()

print("✅ Analysis Completed Successfully!")

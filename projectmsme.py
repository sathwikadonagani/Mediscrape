import requests
from bs4 import BeautifulSoup
import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')  # Force UTF-8 encoding

# Wikipedia URL with disease and symptoms
URL = "https://en.wikipedia.org/wiki/List_of_infectious_diseases"
# Fetch the page content
response = requests.get(URL)
if response.status_code != 200:
    print("❌ Failed to retrieve data")
    exit()

# Parse the page with BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

# Find all tables with class 'wikitable'
tables = soup.find_all("table", {"class": "wikitable"})

disease_data = []

# Loop through all tables to extract disease names and symptoms
for table in tables:
    rows = table.find_all("tr")[1:]  # Skip header row
    for row in rows:
        cols = row.find_all("td")
        if len(cols) >= 2:
            disease_name = cols[0].get_text(strip=True)
            symptoms = cols[1].get_text(separator=", ", strip=True)  # Join symptoms properly
            disease_data.append({"Disease": disease_name, "Symptoms": symptoms})

# Convert to Pandas DataFrame
df = pd.DataFrame(disease_data)

# Save to CSV file
df.to_csv("disease_symptoms.csv", index=False)
##df.to_csv("scraped_data.csv")

print(" Scraping Completed! Data saved to 'disease_symptoms.csv'.")


# Function to search diseases based on symptoms
def search_disease_by_symptom(query):
    # Ensure the Symptoms column is properly handled to avoid errors
    df["Symptoms"] = df["Symptoms"].fillna("")  # Replace NaN with empty strings

    # Search for diseases matching the symptom
    results = df[df["Symptoms"].str.contains(query, case=False, na=False)]

    if results.empty:
        print("\n❌ No matching diseases found.")
    else:
        print("\n🔎 Possible diseases matching your symptom:")
        print(results[["Disease", "Symptoms"]].to_string(index=False))

# Example: Search for diseases related to 'fever'
search_query = input("\nEnter a symptom to search: ")
search_disease_by_symptom(search_query)

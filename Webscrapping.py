import os
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# Get folder path from user
download_folder = input("Enter the full folder path where you want to save datasets: ").strip()
os.makedirs(download_folder, exist_ok=True)  # Ensure the folder exists

# Initialize Selenium WebDriver
options = webdriver.ChromeOptions()
options.add_argument("--headless")  # Run in the background
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Open the website
URL = "https://datasets.ai4bharat.org/shrutilipi/"
driver.get(URL)

# Wait for the page to load completely
wait = WebDriverWait(driver, 15)
wait.until(EC.presence_of_all_elements_located((By.TAG_NAME, "a")))

# Scroll down to ensure all content loads
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(5)  # Allow JavaScript to load content

# Extract all dataset links
links = driver.find_elements(By.TAG_NAME, "a")

# Filter dataset links
language_links = {}
for link in links:
    href = link.get_attribute("href")
    text = link.text.strip()
    if href and href.endswith(".zip"):  # Filtering only zip files
        language_name = href.split("/")[-1].replace(".zip", "")  # Extract language name
        language_links[language_name] = href

driver.quit()  # Close Selenium WebDriver

# Display available languages
if not language_links:
    print("No datasets found. Check the website structure.")
    exit()

print("\nAvailable Languages:")
for idx, lang in enumerate(language_links.keys(), start=1):
    print(f"{idx}. {lang}")

# User selects languages
selected_nums = input("\nEnter the numbers of the languages you want to download (comma-separated): ").split(",")
selected_languages = [list(language_links.keys())[int(num)-1] for num in selected_nums if num.isdigit()]

# Download selected datasets
def download_dataset(language, url):
    """Download the dataset for the specified language."""
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        filename = os.path.join(download_folder, f"{language}.zip")
        with open(filename, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)
        print(f"Downloaded: {filename}")
    else:
        print(f"Failed to download {language}")

for lang in selected_languages:
    download_dataset(lang, language_links[lang])

print(f"\nDownload completed. Check the folder: {download_folder}")
import pandas as pd
import json

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://books.toscrape.com/")

results = []
try:
    books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
    for book in books:
        title = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
        price = book.find_element(By.CLASS_NAME, "price_color").text
        rating_class = book.find_element(By.CSS_SELECTOR, "p.star-rating").get_attribute("class")
        star_rating = rating_class.split()[-1]
    
        if title and star_rating and price:
            new_dict = [{
                "Title": title,
                "Price": price,
                "Rating": star_rating
            }]
            results.append(new_dict)
        else:
            print("One or more values was not found.")
          
except NoSuchElementException: # find_element() raises this exception if nothing matches
    print("Nothing was not found.")

results_df = pd.DataFrame(results)
print(results_df)

results_df.to_csv("get_books.csv", sep = ",")
results_df.to_json("get_books.json")
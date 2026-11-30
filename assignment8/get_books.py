import pandas as pd
import json

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://books.toscrape.com/")

results = []
try:
    link_elements = driver.find_elements(By.XPATH, '/html/body/div/div/div/div/section/div[2]/ol/li[1]')
    for link in link_elements:
        title = link.get_attribute("title")
        price = link.get_attribute("product_price")
        star_rating = link.get_attribute("star-rating Three")
        star_rating = star_rating.replace("star-rating", "").strip()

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
    print("The See also section was not found.")

results_df = pd.DataFrame(results)
print(results_df)

results_df.to_csv("get_books.csv", sep = ",")
results_df.to_json("get_books.json")
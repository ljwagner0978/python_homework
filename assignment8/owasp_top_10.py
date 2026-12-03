import pandas as pd
import json

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://top10.owasp.org/2025/")

# Task 6

results = []
try:
    reasons = driver.find_elements(By.XPATH, '/html/body/div[3]/main/div/div[3]/article/ol/li')
    for reason in reasons:
        title = reason.find_element(By.CSS_SELECTOR, "a").text
        new_title = title.split('-')[1].strip()
        link = reason.find_element(By.CSS_SELECTOR, "a").get_attribute("href")
        vul_dict = {
            'Vulnerability Title': new_title,
            'Link': link
        }
        results.append(vul_dict)
except NoSuchElementException: # find_element() raises this exception if nothing matches
    print("Nothing was not found.")
    
print(results)

results_df = pd.DataFrame(results) 
results_df.to_csv("owasp_top_10.csv", sep = ",", index=False)

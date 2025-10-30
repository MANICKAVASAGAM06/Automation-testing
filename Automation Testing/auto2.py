import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://duckduckgo.com")

time.sleep(2)

search_box = driver.find_element(By.ID, "search_form_input_homepage")
search_box.send_keys("Selenium automation testing")

time.sleep(2)
print("Search text entered.")

driver.quit()

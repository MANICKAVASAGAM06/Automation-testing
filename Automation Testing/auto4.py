import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://duckduckgo.com")

time.sleep(2)

search_box = driver.find_element(By.ID, "search_form_input_homepage")
search_box.send_keys("Selenium Python")

time.sleep(1)

search_button = driver.find_element(By.ID, "search_button_homepage")
search_button.click()

time.sleep(3)

first_result = driver.find_element(By.CSS_SELECTOR, "a.result__a")
href = first_result.get_attribute("href")
print("First result URL:", href)

first_result.click()

time.sleep(5)

print("Navigated to first result.")

driver.quit()

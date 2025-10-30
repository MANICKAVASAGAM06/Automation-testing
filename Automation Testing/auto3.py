import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://duckduckgo.com")

time.sleep(2)

search_box = driver.find_element(By.ID, "search_form_input_homepage")
search_box.send_keys("Selenium WebDriver")

time.sleep(1)

search_button = driver.find_element(By.ID, "search_button_homepage")
search_button.click()

time.sleep(3)

assert "Selenium WebDriver" in driver.page_source
print("Search results page loaded successfully.")

driver.quit()

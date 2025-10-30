import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
driver.get("https://duckduckgo.com")

time.sleep(3)  # Wait for page to load
assert "DuckDuckGo" in driver.title
print("Title verified:", driver.title)

time.sleep(2)
driver.quit()

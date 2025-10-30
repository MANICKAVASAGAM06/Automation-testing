import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
driver.get("https://duckduckgo.com")

# Wait until the search box (by name="q") is visible
search_box = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "q"))
)

# Enter search text and submit using RETURN key
search_box.send_keys("Selenium WebDriver")
time.sleep(1)
search_box.send_keys(Keys.RETURN)

# Wait until search results appear
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "a.result__a"))
)

time.sleep(3)  # Allow time to visually confirm results

# Take a screenshot of the results
driver.save_screenshot("duckduckgo_search_working.png")
print("Search successful and screenshot saved.")

driver.quit()

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

try:
    driver.get("https://example.com/login")

    driver.find_element(By.NAME, "username").send_keys("my_login")
    driver.find_element(By.NAME, "password").send_keys("my_password")
    driver.find_element(By.NAME, "password").send_keys(Keys.RETURN)

    time.sleep(3)

    driver.get("https://example.com/dashboard")

    time.sleep(2)

    elements = driver.find_elements(By.CLASS_NAME, "data-item")

    data = [el.text for el in elements]

    print("Scraped data:", data)

finally:
    driver.quit()
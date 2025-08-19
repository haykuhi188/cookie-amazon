from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import time
import pickle
import os


options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")


service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

driver.maximize_window()
driver.get("https://www.amazon.com/")
driver.find_element(By.XPATH, "//button[text()='Continue shopping']").click()
element = driver.find_element(By.XPATH, '//*[@aria-label="Kitchen & dining"]')
element.click()
driver.find_element(By.ID, "a-autoid-1-announce").click()
time.sleep(10)

pickle.dump(driver.get_cookies(), open(os.getcwd() + "/cookies/cookies.pkl", "wb"))

driver.delete_all_cookies()
driver.refresh()

cookies = pickle.load(open(os.getcwd()+"/cookies/cookies.pkl", "rb"))

for cookie in cookies:
    driver.add_cookie(cookie)
time.sleep(5)
print(cookie)

driver.refresh()
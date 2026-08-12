
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import ElementNotInteractableException
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()
driver.get("https://humanbenchmark.com/tests/aim")
input("Start test, And press enter here")
while True:
    try:
        aim_thing = WebDriverWait(driver,10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-aim-target='true']"))
        )
        ActionChains(driver).move_to_element(aim_thing).click().perform()
        print("clicked")
    except (StaleElementReferenceException, NoSuchElementException, ElementNotInteractableException):
        continue

import math
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()

browser.get("http://suninjuly.github.io/find_link_text")

link_text = str(math.ceil(math.pow(math.pi, math.e) * 10000))

link = browser.find_element(By.LINK_TEXT, link_text)
link.click()

browser.find_element(By.NAME, "first_name").send_keys("Ivan")
browser.find_element(By.NAME, "last_name").send_keys("Ivanov")
browser.find_element(By.NAME, "email").send_keys("abc@domain.com")

time.sleep(10)

browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


code_element = browser.find_element(By.ID, "result")
print(code_element.text)

# Не забудьте закрыть браузер
browser.quit()
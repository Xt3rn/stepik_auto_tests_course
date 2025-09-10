import math
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def calc(x):
	return str(math.log(abs(12*math.sin(int(x)))))


link = "http://suninjuly.github.io/get_attribute.html"
browser = webdriver.Chrome()
browser.get(link)


image = browser.find_element(By.ID)("treasure")
image_x = image.get_attribute("valuex")

print(image_x)
y = calc(image_x)

input = browser.find_element(By.ID)("answer")
input.send_keys(y)


option1 = browser.find_element(By.ID)("robotCheckbox")
option1.click()


option1 = browser.find_element(By.ID)("robotsRule")
option1.click()


button = browser.find_element(By.CLASS_NAME)("btn.btn-default")
button.click()
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.maximize_window()

# ✅ FIXED PATH
driver.get("file:///C:/monalika/sem%206/Devops/CA2%20jenkins/feedback.html")

time.sleep(3)

driver.find_element(By.ID,"name").send_keys("Monalika")
driver.find_element(By.ID,"email").send_keys("test@gmail.com")
driver.find_element(By.ID,"mobile").send_keys("9876543210")

Select(driver.find_element(By.ID,"department")).select_by_visible_text("CSE")

driver.find_element(By.XPATH,"//input[@value='Female']").click()

driver.find_element(By.ID,"feedback").send_keys(
"This is a very good system and helpful for students learning process"
)

driver.find_element(By.ID,"submitBtn").click()

time.sleep(2)

driver.quit()
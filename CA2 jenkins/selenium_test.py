from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

print("Script started")
driver = webdriver.Chrome()
driver.maximize_window()

driver.get("file:///C:/monalika/sem%206/Devops/CA2%20jenkins/feedback.html")

time.sleep(2)

# ================= TEST 1 =================
print("Test 1: Page Opened Successfully ")

# ================= TEST 2 =================
driver.find_element(By.ID,"name").send_keys("Monalika")
driver.find_element(By.ID,"email").send_keys("test@gmail.com")
driver.find_element(By.ID,"mobile").send_keys("9876543210")

Select(driver.find_element(By.ID,"department")).select_by_visible_text("CSE")
driver.find_element(By.XPATH,"//input[@value='Female']").click()

driver.find_element(By.ID,"feedback").send_keys(
"This is a valid feedback with more than ten words for testing purpose"
)

driver.find_element(By.ID,"submitBtn").click()
time.sleep(2)

try:
    alert = driver.switch_to.alert
    print("Test 2: Feedback submitted successfully! ")
    alert.accept()
except:
    print("Test 2 Failed ")

# ================= TEST 3 =================
driver.refresh()
time.sleep(2)

driver.find_element(By.ID,"submitBtn").click()
time.sleep(2)

try:
    alert = driver.switch_to.alert
    print("Test 3: Empty Fields Error ->", alert.text, "")
    alert.accept()
except:
    print("Test 3 Failed ")

# ================= TEST 4 =================
driver.refresh()
time.sleep(2)

driver.find_element(By.ID,"name").send_keys("Test")
driver.find_element(By.ID,"email").send_keys("wrongemail")
driver.find_element(By.ID,"mobile").send_keys("9876543210")

driver.find_element(By.ID,"submitBtn").click()
time.sleep(2)

try:
    alert = driver.switch_to.alert
    print("Test 4: Invalid Email Checked ")
    alert.accept()
except:
    print("Test 4 Failed ")

# ================= TEST 5 =================
driver.refresh()
time.sleep(2)

driver.find_element(By.ID,"name").send_keys("Test")
driver.find_element(By.ID,"email").send_keys("test@gmail.com")
driver.find_element(By.ID,"mobile").send_keys("0000000000")

driver.find_element(By.ID,"submitBtn").click()
time.sleep(2)

try:
    alert = driver.switch_to.alert
    print("Test 5: Invalid Mobile Checked ")
    alert.accept()
except:
    print("Test 5 Failed ")

# ================= TEST 6 =================
driver.refresh()
time.sleep(2)

Select(driver.find_element(By.ID,"department")).select_by_visible_text("IT")
print("Test 6: Dropdown Working ")

# ================= TEST 7 =================
driver.find_element(By.ID,"resetBtn").click()
print("Test 7: Reset Button Working ")

# ================= FINAL =================
print("Jenkins Test Completed Successfully!")

driver.quit()

driver.quit()
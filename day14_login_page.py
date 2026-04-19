from selenium import webdriver
from selenium.webdriver.common.by import By



driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.implicitly_wait(10)
name=driver.find_element(By.XPATH,"//input[@name='name']")
name.send_keys("karthi")
email=driver.find_element(By.XPATH,"//input[@name='email']")
email.send_keys("karthi@gmail.com")
password=driver.find_element(By.XPATH,"//input[@type='password']")
password.send_keys("123")
checkbox=driver.find_element(By.XPATH,"//input[@type='checkbox']")
checkbox.click()
status=driver.find_element(By.XPATH,'//input[@value="option1"]')
status.click()

assert name.get_attribute('value')== 'karthi', "name is mismatch"
print("excuted succesfully")

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://d3p754g64cwgm1.cloudfront.net/login")

wait = WebDriverWait(driver, 20)

username = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[formcontrolname='username']")))
password = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[formcontrolname='password']")))

username.send_keys("dperez@bimbonet.mx")
password.send_keys("MCNchdlp)*2024")

# 🔥 En vez de click
password.send_keys(Keys.ENTER)

wait.until(EC.url_contains("/productos/grupos"))

print("LOGIN EXITOSO")
print("URL actual:", driver.current_url)

input("Presiona ENTER para cerrar...")
driver.quit()
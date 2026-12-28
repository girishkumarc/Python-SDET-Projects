from selenium.webdriver import Chrome,ChromeOptions
from time import sleep

opts= ChromeOptions()
sleep(3)
driver=Chrome(opts)

driver.get("https://orangehrm.com/")
sleep(3)
driver.findelement("")

driver.close

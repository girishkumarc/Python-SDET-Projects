from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from time import sleep
class LoginPAge:
    textbox_username_ID="Email"
    textbox_userpassword_id="Password"
    textbox_Login_button_xpath="//button[contains(text(),'Log in')]"
    link_logout_linktest="Logout"

    def __init__(self,driver):
        self.driver=driver

    def setUsername(self,username):
        self.driver.find_element(By.ID,self.textbox_username_ID).clear()
        self.driver.find_element(By.ID,self.textbox_username_ID).send_keys(username)
    def setPassword(self,password):
        self.driver.find_element(By.ID,self.textbox_userpassword_id).clear()
        self.driver.find_element(By.ID,self.textbox_userpassword_id).send_keys(password)
    def clickLogin(self):
        self.driver.find_element(By.XPATH,self.textbox_Login_button_xpath).click()
        sleep(4)


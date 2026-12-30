import pytest
from selenium import webdriver
from PageObjects.LoginPage import LoginPAge

class Test_001_Login:
    baseURL="https://admin-demo.nopcommerce.com/login?returnUrl=%2Fadmin%2F"
    username="admin@yourstore.com"
    password="admin"
    def test_homePageTitle(self,setup):
        self.driver=setup
        self.driver.get(self.baseURL)
        act_title=self.driver.title
        self.driver.close()
        if act_title=="nopCommerce demo store. Login":

            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\ScreenShots\\"+"test_HomePageTitle.png")
            self.driver.close()
            assert False
    def test_login(self,setup):
        self.driver=setup
        self.driver.get(self.baseURL)
        self.lp=LoginPAge(self.driver)
        self.lp.setUsername(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        act_title=self.driver.title
        self.driver.close()
        if act_title=="Dashboard / nopCommerce administration":
            assert True
        else:
            assert False





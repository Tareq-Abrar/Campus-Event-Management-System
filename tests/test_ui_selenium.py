import os,pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
@pytest.mark.selenium
@pytest.mark.skipif(os.getenv("RUN_SELENIUM")!="1",reason="Set RUN_SELENIUM=1 to run browser test")
def test_homepage_in_browser():
    options=webdriver.ChromeOptions(); options.add_argument("--headless=new"); options.add_argument("--no-sandbox")
    driver=webdriver.Chrome(options=options)
    try:
        driver.get(os.getenv("APP_URL","http://127.0.0.1:5000")); assert "Campus Event Manager" in driver.title; assert driver.find_element(By.NAME,"title")
    finally: driver.quit()

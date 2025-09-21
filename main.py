from selenium import webdriver
from selenium.webdriver.common.by import By
import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver=webdriver.Chrome(options=chrome_options)
url="https://orteil.dashnet.org/experiments/cookie/"
driver.get(url)

cookie=driver.find_element(By.ID, value="cookie")
store=driver.find_elements(By.CSS_SELECTOR, value="#store div")
store_id=[item.get_attribute("id")for item in store][:-1]

price_list=[]
for article_id in store_id:
    article_price=(str((driver.find_element(By.ID, value=article_id).text.split('\n')[0]).split('-')[1]).strip()).replace(',','')
    price_list.append(int(article_price))


five_min=time.time() + 120
timeout = time.time() + 5
while True:
    cookie.click()

    money = str(driver.find_element(By.ID, value="money").text)
    money = int(money.replace(',', ''))
    if time.time() > timeout:
        pos_max = -1
        for i in range(len(price_list)):
            if money > price_list[i]:
                pos_max = i
        if pos_max != -1:
            store[pos_max].click()
        timeout = time.time() + 5
    if time.time() > five_min:
        cookie_per_s = driver.find_element(by=By.ID, value="cps").text
        print(cookie_per_s)
        break
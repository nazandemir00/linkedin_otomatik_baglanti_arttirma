from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time, random

options = webdriver.ChromeOptions()
options.add_argument("--disable-gpu")
options.add_argument("--log-level=3")
driver = webdriver.Chrome(options=options)

driver.get("https://www.linkedin.com/login")
time.sleep(2)
driver.find_element(By.ID, "username").send_keys("BURAYA_MAİL")
driver.find_element(By.ID, "password").send_keys("BURAYA_ŞİFRE", Keys.RETURN)
time.sleep(5)

driver.get("https://www.linkedin.com/mynetwork/")

time.sleep(5)

sent_count = 0
max_requests = 100  # Günlük limit

while sent_count < max_requests:
    connect_buttons = driver.find_elements(By.XPATH, "//span[text()='Bağlantı kur']/..")

    if not connect_buttons:
        print("Yeni öneri yok, sayfa yenileniyor...")
        driver.refresh()
        time.sleep(5)
        continue

    for button in connect_buttons:
        try:
            button.click()
            sent_count += 1
            print(f"{sent_count} istek gönderildi.")
            time.sleep(random.uniform(2, 4))
            if sent_count >= max_requests:
                break
        except:
            pass

    # Aşağı kaydır
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
    time.sleep(3)

print("İşlem tamamlandı.")
driver.quit()

from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager
import time

firefox_options = Options()
firefox_options.add_argument("--start-maximized")

service = Service(
    executable_path=GeckoDriverManager().install()
)

driver = webdriver.Firefox(
    service=service,
    options=firefox_options
)

try:
    driver.get("http://www.guiadosquadrinhos.com/todas-capas-disponiveis")
    wait = WebDriverWait(driver, 20)
    
    original_window = driver.current_window_handle

    while True:
        lista = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "Lista_album_capas"))
        )
        itens = lista.find_elements(By.TAG_NAME, "li")

        links = []
        for item in itens[:1]:
            a = item.find_element(By.TAG_NAME, "a")
            link = a.get_attribute("href")
            links.append(link)

        driver.switch_to.new_window("tab")
        for link in links:
            driver.get(link)
            time.sleep(3)
        driver.close()
        driver.switch_to.window(original_window)

        page_btns_controller = driver.find_element(By.ID, "MainContent_lstProfileView_dataPagerNumeric2")
        page_btns = page_btns_controller.find_elements(By.TAG_NAME, "a")
        
        if len(page_btns) > 2:
            print("Found next page button")
            next_page_btn = page_btns[-2]
            next_page_btn.click()
            # Wait for the page to reload
            wait.until(EC.staleness_of(lista))
            wait.until(
                EC.presence_of_element_located((By.CLASS_NAME, "Lista_album_capas"))
            )
        else:
            print("Button not found, breaking loop")
            break

finally:
    driver.quit()

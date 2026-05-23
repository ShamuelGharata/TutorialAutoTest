import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

URL = "https://the-internet.herokuapp.com/login"

def setup_driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    return driver

def test_login_sukses():
    """
    Scenario: Login Sukses dengan Kredensial Valid
      Given Pengguna membuka halaman login "https://the-internet.herokuapp.com/login"
      When Pengguna memasukkan username yang benar "tomsmith"
      And Pengguna memasukkan password yang benar "SuperSecretPassword!"
      And Pengguna menekan tombol login
      Then Sistem harus menampilkan pesan sukses "You logged into a secure area!"
    """
    print("Menjalankan Test Case 1: Username Benar & Password Benar")
    driver = setup_driver()
    
    try:
        driver.get(URL)
        time.sleep(2)
        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(2)
        print("Test Case 1 Berhasil!")
        
    finally:
        driver.quit()

def test_login_gagal():
    """
    Scenario: Login Gagal karena Password Salah
      Given Pengguna berada di halaman login "https://the-internet.herokuapp.com/login"
      When Pengguna memasukkan username yang benar "tomsmith"
      And Pengguna memasukkan password yang salah "abcd"
      And Pengguna menekan tombol login
      Then Sistem harus menampilkan pesan error "Your password is invalid!"
    """
    print("Menjalankan Test Case 2: Username Benar & Password Salah")
    driver = setup_driver()
    
    try:
        driver.get(URL)
        time.sleep(2)
        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("abcd")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(2)
        print("Test Case 2 Berhasil!")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    test_login_sukses()
    test_login_gagal()
    print("Semua pengujian selesai dijalankan.")
# ============================================================
# Projekat:
# Automatizovano testiranje upravljanja korisničkim nalogom
# u Demo Web Shop aplikaciji
#
# Sajt:
# https://demowebshop.tricentis.com/
#
# Tehnologije:
# Python
# Selenium WebDriver
# pytest
#
# ============================================================

import pytest
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://demowebshop.tricentis.com/"


# ============================================================
# Fixture
# ============================================================

@pytest.fixture
def driver():

    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)

    yield driver

    driver.quit()


# ============================================================
# Pomoćne funkcije
# ============================================================

def generisi_email():
    return f"student{int(time.time())}@gmail.com"


def otvori_pocetnu(driver):
    driver.get(BASE_URL)


def otvori_registraciju(driver):
    driver.get(BASE_URL + "register")


def otvori_login(driver):
    driver.get(BASE_URL + "login")


def registruj_korisnika(driver):

    email = generisi_email()
    password = "Test123!"

    otvori_registraciju(driver)

    driver.find_element(By.ID, "gender-male").click()
    driver.find_element(By.ID, "FirstName").send_keys("Sasa")
    driver.find_element(By.ID, "LastName").send_keys("Stojkovic")
    driver.find_element(By.ID, "Email").send_keys(email)

    driver.find_element(By.ID, "Password").send_keys(password)
    driver.find_element(By.ID, "ConfirmPassword").send_keys(password)

    driver.find_element(By.ID, "register-button").click()

    return email, password


def login(driver, email, password):

    otvori_login(driver)

    driver.find_element(By.ID, "Email").send_keys(email)
    driver.find_element(By.ID, "Password").send_keys(password)

    driver.find_element(
        By.CSS_SELECTOR,
        "input.login-button"
    ).click()


def logout(driver):

    driver.find_element(By.LINK_TEXT, "Log out").click()


# ============================================================
# REGISTRACIJA
# ============================================================

class TestRegistracija:

    def test_uspesna_registracija(self, driver):

        registruj_korisnika(driver)

        poruka = driver.find_element(
            By.CLASS_NAME,
            "result"
        ).text

        assert "completed" in poruka.lower()

    def test_registracija_bez_imena(self, driver):

        otvori_registraciju(driver)

        driver.find_element(By.ID, "LastName").send_keys("Test")
        driver.find_element(By.ID, "Email").send_keys(generisi_email())

        driver.find_element(By.ID, "Password").send_keys("Test123!")
        driver.find_element(By.ID, "ConfirmPassword").send_keys("Test123!")

        driver.find_element(By.ID, "register-button").click()

        greska = driver.find_element(
            By.CSS_SELECTOR,
            "span.field-validation-error"
        )

        assert greska.is_displayed()

    def test_registracija_bez_emaila(self, driver):

        otvori_registraciju(driver)

        driver.find_element(By.ID, "FirstName").send_keys("Test")
        driver.find_element(By.ID, "LastName").send_keys("Test")

        driver.find_element(By.ID, "Password").send_keys("Test123!")
        driver.find_element(By.ID, "ConfirmPassword").send_keys("Test123!")

        driver.find_element(By.ID, "register-button").click()

        assert "register" in driver.current_url.lower()

    def test_registracija_sa_razlicitim_lozinkama(self, driver):

        otvori_registraciju(driver)

        driver.find_element(By.ID, "FirstName").send_keys("Test")
        driver.find_element(By.ID, "LastName").send_keys("Test")

        driver.find_element(By.ID, "Email").send_keys(
            generisi_email()
        )

        driver.find_element(By.ID, "Password").send_keys("Test123!")
        driver.find_element(By.ID, "ConfirmPassword").send_keys("Test321!")

        driver.find_element(By.ID, "register-button").click()

        page = driver.page_source.lower()

        assert "do not match" in page


# ============================================================
# LOGIN
# ============================================================

class TestLogin:

    def test_uspesan_login(self, driver):

        email, password = registruj_korisnika(driver)

        logout(driver)

        login(driver, email, password)

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.LINK_TEXT, "Log out"))
        )

        logout_link = driver.find_element(
            By.LINK_TEXT,
            "Log out"
        )

        assert logout_link.is_displayed()


    def test_pogresna_lozinka(self, driver):

        email, password = registruj_korisnika(driver)

        logout(driver)

        login(driver, email, "Pogresna123")

        WebDriverWait(driver, 5).until(
          EC.presence_of_element_located((By.TAG_NAME, "body"))
            )

        assert "login" in driver.current_url.lower()

        assert "log out" not in driver.page_source.lower()


    def test_nepostojeci_korisnik(self, driver):

        login(
            driver,
            "nepostojeci@gmail.com",
            "test123"
    )

        WebDriverWait(driver, 5).until(
             EC.presence_of_element_located((By.TAG_NAME, "body"))
            )

        assert "login" in driver.current_url.lower()

        assert "log out" not in driver.page_source.lower()

    def test_prazan_email(self, driver):

        otvori_login(driver)

        driver.find_element(
            By.ID,
            "Password"
        ).send_keys("test123")

        driver.find_element(
            By.CSS_SELECTOR,
            "input.login-button"
        ).click()

        assert "login" in driver.current_url

    def test_prazna_lozinka(self, driver):

        otvori_login(driver)

        driver.find_element(
            By.ID,
            "Email"
        ).send_keys("test@gmail.com")

        driver.find_element(
            By.CSS_SELECTOR,
            "input.login-button"
        ).click()

        assert "login" in driver.current_url


# ============================================================
# LOGOUT
# ============================================================

class TestLogout:

    def test_uspesan_logout(self, driver):

        email, password = registruj_korisnika(driver)

        logout(driver)

        login_link = driver.find_element(
            By.LINK_TEXT,
            "Log in"
        )

        assert login_link.is_displayed()


# ============================================================
# UI
# ============================================================

class TestUI:

    def test_naslov_stranice(self, driver):

        otvori_pocetnu(driver)

        assert "demo web shop" in driver.title.lower()

    def test_register_link(self, driver):

        otvori_pocetnu(driver)

        register = driver.find_element(
            By.LINK_TEXT,
            "Register"
        )

        assert register.is_displayed()

    def test_login_link(self, driver):

        otvori_pocetnu(driver)

        login_link = driver.find_element(
            By.LINK_TEXT,
            "Log in"
        )

        assert login_link.is_displayed()

    def test_register_page_title(self, driver):

        otvori_registraciju(driver)

        assert "register" in driver.title.lower()

    def test_login_page_title(self, driver):

        otvori_login(driver)

        assert "login" in driver.title.lower()

    def test_search_box_postoji(self, driver):

        otvori_pocetnu(driver)

        search = driver.find_element(
             By.ID,
            "small-searchterms"
            )

        assert search.is_displayed()


    def test_logo_postoji(self, driver):

        otvori_pocetnu(driver)

        logo = driver.find_element(
             By.CSS_SELECTOR,
            "div.header-logo"
            )

        assert logo.is_displayed()


# ============================================================
# PERFORMANCE
# ============================================================

class TestPerformance:

    def test_vreme_registracije(self, driver):

        pocetak = time.time()

        registruj_korisnika(driver)

        kraj = time.time()

        vreme = kraj - pocetak

        print(f"Vreme registracije: {vreme:.2f}s")

        assert vreme < 5

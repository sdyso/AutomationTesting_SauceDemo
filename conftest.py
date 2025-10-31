import pytest
import pytest_html 
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    
    # --- 1. SETUP CHROME OPTIONS (VERSI PALING LENGKAP) ---
    print("\n[Setup] Menyiapkan Chrome Options (Anti-Popup)...")
    chrome_options = Options()
    
    # Mematikan password manager & peringatan kebocoran data
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
    chrome_options.add_experimental_option("prefs", prefs)
    chrome_options.add_argument("--disable-features=PasswordLeakDetectionWarning")
    chrome_options.add_argument("--disable-save-password-bubble")
    
    # Menyembunyikan "Chrome is being controlled"
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)

    # --- 2. SETUP DRIVER ---
    print("\n[Setup] Membuka browser Chrome...")
    driver_service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=driver_service, options=chrome_options) 
    
    driver.maximize_window()
    driver.implicitly_wait(5) # (Ini akan kita ganti nanti)

    yield driver 

    # --- TEARDOWN ---
    print("\n[Teardown] Menutup browser...")
    driver.quit()

# --- HOOK UNTUK SCREENSHOT SAAT GAGAL ---
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        try:
            driver = item.funcargs['driver'] 
            screenshot_name = f"failed_{item.name}.png"
            screenshot_path = f"reports/{screenshot_name}"

            driver.save_screenshot(screenshot_path)
            print(f"\n[Screenshot Gagal] Disimpan di: {screenshot_path}")

            extra = getattr(report, "extra", [])
            extra.append(pytest_html.extras.png(screenshot_path))
            report.extra = extra
        except Exception as e:
            print(f"Error saat mengambil screenshot: {e}")
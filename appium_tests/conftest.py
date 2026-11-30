import pytest

from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.support.ui import WebDriverWait

APPIUM_URL = "http://127.0.0.1:4723"

APP_PACKAGE = "ru.netology.testing.uiautomator"
APP_ACTIVITY = f"{APP_PACKAGE}.MainActivity"
DEVICE_UDID = "emulator-5554"
DEVICE_NAME = "Pixel"
DEFAULT_TIMEOUT = 10


def build_options() -> UiAutomator2Options:
    return UiAutomator2Options().load_capabilities(
        {
            "platformName": "Android",
            "appium:automationName": "UiAutomator2",
            "appium:deviceName": DEVICE_NAME,
            "appium:udid": DEVICE_UDID,
            "appium:appPackage": APP_PACKAGE,
            "appium:appActivity": APP_ACTIVITY,
        }
    )


@pytest.fixture(scope="function")
def driver():
    android_driver = webdriver.Remote(APPIUM_URL, options=build_options())
    try:
        yield android_driver
    finally:
        android_driver.quit()


@pytest.fixture(scope="function")
def wait(driver):
    return WebDriverWait(driver, DEFAULT_TIMEOUT)

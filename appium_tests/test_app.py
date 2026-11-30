from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC


def test_set_empty_string(driver):
    field_input = driver.find_element(AppiumBy.ID, "userInput")
    field_input.send_keys("   ")

    btn_change = driver.find_element(AppiumBy.ID, "buttonChange")
    btn_change.click()

    main_string= driver.find_element(AppiumBy.ID, "textToBeChanged")
    assert main_string.text== "Hello UiAutomator!"


def test_open_text_in_new_activity(driver, wait):
    field_input = driver.find_element(AppiumBy.ID, "userInput")
    field_input.send_keys("New Text")

    btn_new_activity = driver.find_element(AppiumBy.ID, "buttonActivity")
    btn_new_activity.click()

    new_activity_string = wait.until(EC.visibility_of_element_located((AppiumBy.ID, "text")))
    assert new_activity_string.text == "New Text"

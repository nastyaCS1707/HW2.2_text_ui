
from selenium.webdriver.support import expected_conditions as EC

from locators import INPUT_FIELD, BTN_CHANGE, CHANGED_STRING, BTN_ACTIVITY, ACTIVITY_TEXT


def test_set_empty_string(driver):
    expected_text = "Hello UiAutomator!"

    field_input = driver.find_element(*INPUT_FIELD )
    field_input.send_keys("   ")

    btn_change = driver.find_element(*BTN_CHANGE)
    btn_change.click()

    main_string= driver.find_element(*CHANGED_STRING)
    assert main_string.text == expected_text


def test_open_text_in_new_activity(driver, wait):
    expected_text = "New Text"
    field_input = driver.find_element(*INPUT_FIELD)
    field_input.send_keys("New Text")

    btn_new_activity = driver.find_element(*BTN_ACTIVITY)
    btn_new_activity.click()

    new_activity_string = wait.until(EC.visibility_of_element_located(ACTIVITY_TEXT))
    assert new_activity_string.text == expected_text

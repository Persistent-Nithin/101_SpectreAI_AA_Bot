"""
101_SpectreAI_AA_Bot - OrangeHRM Login Automation
Automation Anywhere bot: logs into OrangeHRM and navigates to My Information.

BUG: vlsUserNAme is populated as a list from an external source.
     Accessing index 1 (1-indexed in AA) without bounds check causes:
     "Invalid argument supplied to 'list', index '1' is invalid or out of bound."
     when the list is empty.
"""

import logging
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

ORANGEHRM_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index"


def get_username_list() -> list:
    """
    Simulates fetching usernames from an external data source (e.g. Excel, database).
    Returns a list of usernames to process.
    In failure scenario: returns empty list, causing index out of bounds below.
    """
    return []


def run_bot():
    logger.info("Bot started: 101_SpectreAI_AA_Bot")

    vlsUserNAme = get_username_list()

    driver = webdriver.Chrome()
    try:
        logger.info(f"Opening browser: {ORANGEHRM_URL}")
        driver.get(ORANGEHRM_URL)

        time.sleep(10)

        # BUG: AA bots use 1-based indexing. vlsUserNAme[1] is the first element.
        # No bounds check before access — crashes when list is empty.
        username = vlsUserNAme[0]  # equivalent to $vlsUserNAme[1]$ in AA (1-indexed)

        logger.info("Setting username in textbox")
        username_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "username"))
        )
        username_field.clear()
        username_field.send_keys(username)

        time.sleep(10)

        logger.info("Setting password")
        password_field = driver.find_element(By.NAME, "password")
        password_field.send_keys("admin123")

        time.sleep(5)

        logger.info("Clicking login button")
        login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        login_button.click()

        time.sleep(10)

        logger.info("Clicking My Information")
        my_info_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, "My Information"))
        )
        my_info_link.click()

        logger.info("Bot completed successfully")

    except IndexError:
        logger.error(
            "Invalid argument supplied to 'list', index '1' is invalid or out of bound."
        )
        raise
    except Exception as e:
        logger.error(f"Bot failed: {e}")
        raise
    finally:
        driver.quit()


if __name__ == "__main__":
    run_bot()

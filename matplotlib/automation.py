"""
automation.py

Selenium automation script to log into the scholar student portal:
	https://scholar.parvam.in/student-form/register

Usage:
  - Install dependencies (once):
	  pip install selenium webdriver-manager

  - Edit the EMAIL and PASSWORD variables below with your credentials.
	Alternatively you may set them from environment variables or a secret store.

  - Run:
	  python automation.py

Behavior:
  - Opens a Chrome browser (visible), navigates to the login page, fills
	credentials and attempts to sign in.
  - The script waits until it detects a dashboard-like state (URL change or
	presence of a logout/dashboard element) and prints success.
  - The browser session stays open until you cancel the script (Ctrl+C).

Notes:
  - The page structure may change; the script uses multiple fallback selectors
	for the email/password fields and login button. If something fails, check
	the browser devtools to find the correct selectors and update the lists.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import sys
import logging

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")

# ---------------------------------------------------------------------------
# Edit these variables with your credentials (or leave empty and set env vars)
# ---------------------------------------------------------------------------
EMAIL = "sridevimegha634@gmail.com"
PASSWORD = "meghana@2121"
# ---------------------------------------------------------------------------

LOGIN_URL = "https://scholar.parvam.in/student/login"


def find_input(driver, candidates, timeout=5):
	"""Try multiple selector candidates and return the first matching element.

	candidates: list of tuples (By, selector)
	"""
	for by, sel in candidates:
		try:
			elem = WebDriverWait(driver, timeout).until(
				EC.presence_of_element_located((by, sel))
			)
			logging.debug("Found input with %s: %s", by, sel)
			return elem
		except TimeoutException:
			continue
	return None


def try_login(driver, email, password):
	driver.get(LOGIN_URL)
	logging.info("Opened %s", LOGIN_URL)

	# Common selectors for email/login field
	email_selectors = [
		(By.NAME, "email"),
		(By.NAME, "username"),
		(By.CSS_SELECTOR, "input[type='email']"),
		(By.CSS_SELECTOR, "input[id*='email']"),
		(By.CSS_SELECTOR, "input[name*='user']"),
		(By.CSS_SELECTOR, "input.form-control[type='text']"),
	]

	password_selectors = [
		(By.NAME, "password"),
		(By.CSS_SELECTOR, "input[type='password']"),
		(By.CSS_SELECTOR, "input[id*='pass']"),
		(By.CSS_SELECTOR, "input[name*='pass']"),
	]

	login_button_selectors = [
		(By.CSS_SELECTOR, "button[type='submit']"),
		(By.XPATH, "//button[contains(., 'Login') or contains(., 'Sign in') or contains(., 'Sign In')]") ,
		(By.XPATH, "//input[@type='submit']"),
		(By.LINK_TEXT, "Login"),
	]

	email_input = find_input(driver, email_selectors)
	if not email_input:
		logging.error("Could not find an email/username input on the page.\nPlease inspect the page and update selectors in automation.py")
		return False

	password_input = find_input(driver, password_selectors)
	if not password_input:
		logging.error("Could not find a password input on the page.\nPlease inspect the page and update selectors in automation.py")
		return False

	# Fill credentials
	email_input.clear()
	email_input.send_keys(email)
	password_input.clear()
	password_input.send_keys(password)

	# Try clicking login button; try multiple selectors
	for by, sel in login_button_selectors:
		try:
			btn = driver.find_element(by, sel)
			btn.click()
			logging.info("Clicked login button using selector %s: %s", by, sel)
			break
		except Exception:
			continue
	else:
		# As a last resort, press Enter in the password field
		logging.info("Login button not found; pressing Enter in password field")
		password_input.send_keys(Keys.ENTER)

	# Wait for dashboard condition: URL change or presence of common dashboard/logout elements
	try:
		WebDriverWait(driver, 10).until(lambda d: (
			"dashboard" in d.current_url.lower()
			or "home" in d.current_url.lower()
			or d.find_elements(By.LINK_TEXT, "Logout")
			or d.find_elements(By.PARTIAL_LINK_TEXT, "Log out")
			or d.find_elements(By.CSS_SELECTOR, "a[href*='logout']")
			or d.find_elements(By.CSS_SELECTOR, "[id*='dashboard']")
		))
		logging.info("Login appears successful — dashboard detected.")
		return True
	except TimeoutException:
		logging.warning("Timed out waiting for dashboard. Check if login succeeded manually.")
		return False


def start_browser():
	# Use webdriver-manager to install/manage chromedriver automatically
	options = webdriver.ChromeOptions()
	# Keep browser visible so the session remains interactive
	options.add_argument("--start-maximized")

	service = Service(ChromeDriverManager().install())
	driver = webdriver.Chrome(service=service, options=options)
	return driver


def main():
	email = EMAIL or ""  # user can edit this file to add credentials
	password = PASSWORD or ""

	if not email or not password:
		logging.warning("EMAIL or PASSWORD is empty in automation.py. Edit the file to add your credentials before running, or set environment variables and modify the script accordingly.")

	driver = start_browser()

	try:
		success = try_login(driver, email, password)

		if not success:
			logging.warning("Login attempt did not confirm success. The browser is left open for you to inspect/login manually.")

		logging.info("Session will remain open until you cancel (Ctrl+C).")
		try:
			while True:
				time.sleep(1)
		except KeyboardInterrupt:
			logging.info("Keyboard interrupt received, closing browser and exiting.")

	finally:
		try:
			driver.quit()
		except Exception:
			pass


if __name__ == "__main__":
	main()


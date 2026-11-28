"""Module M5 - Map UI (hosted website). Technique: Selenium WebDriver UI automation. Owner: Member 4.

Runs against the live site. The backend is on a free Render server that sleeps when idle,
so the first page load can take up to a minute. These tests never change live traffic data.
Run only these with:  pytest -m ui
"""
import os
import pytest

selenium = pytest.importorskip("selenium")
from selenium import webdriver                                    # noqa: E402
from selenium.webdriver.common.by import By                       # noqa: E402
from selenium.webdriver.support.ui import Select, WebDriverWait   # noqa: E402

SITE_URL = os.environ.get("SITE_URL", "https://tourmaline-moxie-575501.netlify.app/")
BACKEND_WAIT = 90  # seconds, covers Render cold start

pytestmark = pytest.mark.ui


@pytest.fixture(scope="module")
def browser():
    options = webdriver.ChromeOptions()
    if os.environ.get("HEADLESS", "1") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,1000")
    driver = webdriver.Chrome(options=options)
    driver.get(SITE_URL)
    # Wait until the location dropdowns are filled from the backend (placeholder + 10 locations)
    WebDriverWait(driver, BACKEND_WAIT).until(
        lambda d: len(Select(d.find_element(By.ID, "source-select")).options) == 11
    )
    yield driver
    driver.quit()


def set_slider(driver, value):
    slider = driver.find_element(By.ID, "severity")
    driver.execute_script(
        "arguments[0].value = arguments[1];"
        "arguments[0].dispatchEvent(new Event('input'));", slider, str(value))


def test_tc_ui01_page_title_and_heading(browser):
    heading = browser.find_element(By.TAG_NAME, "h1").text
    assert "Smart Traffic Routing" in heading


def test_tc_ui02_all_dropdowns_list_10_locations(browser):
    for select_id in ["source-select", "destination-select", "report-from", "report-to"]:
        options = Select(browser.find_element(By.ID, select_id)).options
        assert len(options) == 11   # 1 placeholder + 10 locations


def test_tc_ui03_compute_route_shows_summary(browser):
    Select(browser.find_element(By.ID, "source-select")).select_by_value("Whitefield")
    Select(browser.find_element(By.ID, "destination-select")).select_by_value("Jayanagar")
    browser.find_element(By.CSS_SELECTOR, "#route-form button[type=submit]").click()
    WebDriverWait(browser, BACKEND_WAIT).until(
        lambda d: d.find_element(By.ID, "route-status").text == "Route found."
    )
    assert "Whitefield" in browser.find_element(By.ID, "route-path").text
    assert "mins" in browser.find_element(By.ID, "route-cost").text
    browser.save_screenshot("ui_route_found.png")


def test_tc_ui04_same_source_destination_blocked_in_ui(browser):
    Select(browser.find_element(By.ID, "source-select")).select_by_value("Jayanagar")
    Select(browser.find_element(By.ID, "destination-select")).select_by_value("Jayanagar")
    browser.find_element(By.CSS_SELECTOR, "#route-form button[type=submit]").click()
    assert browser.find_element(By.ID, "route-status").text == \
        "Select different nodes for source and destination."


@pytest.mark.parametrize("value, label", [
    (0, "LOW"), (5, "LOW"),          # LOW upper boundary
    (6, "MEDIUM"), (10, "MEDIUM"),   # MEDIUM boundaries
    (11, "HIGH"), (20, "HIGH"),      # HIGH boundaries
])
def test_tc_ui05_severity_label_boundaries(browser, value, label):
    set_slider(browser, value)
    assert browser.find_element(By.ID, "severity-value").text == str(value)
    assert browser.find_element(By.ID, "severity-level").text == label


def test_tc_ui06_report_same_road_ends_blocked(browser):
    Select(browser.find_element(By.ID, "report-from")).select_by_value("Koramangala")
    Select(browser.find_element(By.ID, "report-to")).select_by_value("Koramangala")
    browser.find_element(By.CSS_SELECTOR, "#report-form button[type=submit]").click()
    assert browser.find_element(By.ID, "report-result").text == "Select two different nodes."


def test_tc_ui07_slider_limits_are_0_and_20(browser):
    slider = browser.find_element(By.ID, "severity")
    assert slider.get_attribute("min") == "0"
    assert slider.get_attribute("max") == "20"
    browser.save_screenshot("ui_report_panel.png")

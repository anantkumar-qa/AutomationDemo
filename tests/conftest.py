"""
Pytest configuration and fixtures for Playwright tests
"""

import pytest
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page


@pytest.fixture(scope="session")
def browser():
    """Browser fixture for the entire test session"""
    with sync_playwright() as p:
        # Launch browser with specific options
        browser = p.chromium.launch(
            headless=False,  # visible headed mode
            slow_mo=150,     # medium speed for readable but fast execution
            args=[
                '--start-maximized',
                '--disable-web-security',
                '--disable-features=VizDisplayCompositor',
                '--window-position=0,0',  # Position window at top-left
                '--window-size=1920,1080'  # Set specific window size
            ]
        )
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def context(browser: Browser):
    """Browser context fixture for each test"""
    # Use actual window size as viewport for proper alignment in headed mode
    context = browser.new_context(
        viewport=None,
        user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        device_scale_factor=1.0,
        is_mobile=False,
        has_touch=False
    )
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext):
    """Page fixture for each test"""
    page = context.new_page()
    
    # Set default timeout
    page.set_default_timeout(30000)
    page.set_default_navigation_timeout(30000)
    
    # Enable request/response logging
    page.on("request", lambda request: print(f"Request: {request.method} {request.url}"))
    page.on("response", lambda response: print(f"Response: {response.status} {response.url}"))
    
    yield page
    page.close()


@pytest.fixture(scope="function")
def dashboard_page(page: Page):
    """Dashboard page object fixture"""
    from pages.Dashboard_Demo_page import DashboardDemoPage
    return DashboardDemoPage(page)


# Pytest hooks
def pytest_configure(config):
    """Configure pytest with custom settings"""
    config.addinivalue_line(
        "markers", "smoke: mark test as smoke test"
    )
    config.addinivalue_line(
        "markers", "regression: mark test as regression test"
    )
    config.addinivalue_line(
        "markers", "dashboard: mark test as dashboard related"
    )
    config.addinivalue_line(
        "markers", "login: mark test as login related"
    )
    config.addinivalue_line(
        "markers", "flow: mark test as flow related"
    )
    config.addinivalue_line(
        "markers", "simple: mark test as simple test"
    )


def pytest_collection_modifyitems(config, items):
    """Modify test collection"""
    for item in items:
        # Add markers based on test names
        if "login" in item.name:
            item.add_marker(pytest.mark.login)
        if "flow" in item.name:
            item.add_marker(pytest.mark.flow)
        if "dashboard" in item.name:
            item.add_marker(pytest.mark.dashboard)


def pytest_html_report_title(report):
    """Set custom HTML report title"""
    report.title = "DataInsight Dashboard Demo Test Report"


def pytest_html_results_summary(prefix, summary, postfix):
    """Customize HTML report summary"""
    prefix.extend([f"<p>Test Environment: DataInsight Dashboard Demo</p>"])
    prefix.extend([f"<p>Browser: Chromium</p>"])
    prefix.extend([f"<p>Test Framework: Playwright + Pytest</p>"])

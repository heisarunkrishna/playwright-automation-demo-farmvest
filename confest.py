import pytest
import pytest_html
import os
from datetime import datetime


# Create screenshots folder automatically
def pytest_configure(config):
    os.makedirs("screenshots", exist_ok=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    report = outcome.get_result()

    # Run only after test execution
    if report.when == "call":
        page = getattr(item.function, "page", None)

        if page:
            # Add timestamp to avoid overwrite
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = f"screenshots/{item.name}_{timestamp}.png"

            page.screenshot(path=screenshot_path)

            # Attach to HTML report
            extra = getattr(report, "extra", [])
            extra.append(pytest_html.extras.image(screenshot_path))
            report.extra = extra

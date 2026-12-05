import sys

import chromedriver_autoinstaller
import pytest
from selenium.webdriver.chrome.options import Options as ChromeOptions

# Ensure a matching chromedriver is available when browser integration tests run.
if sys.version_info >= (3, 11, 5):
    chromedriver_autoinstaller.install()


def pytest_configure(config):
    # ensure dash[testing] fixtures are available
    config.addinivalue_line("markers", "integration: integration tests for dash apps")


def pytest_collection_modifyitems(items):
    if sys.version_info >= (3, 11, 5):
        return

    skip_integration = pytest.mark.skip(
        reason="Dash browser-testing dependencies require Python 3.11.5 or newer."
    )
    for item in items:
        if "integration" in item.path.parts:
            item.add_marker(skip_integration)


@pytest.hookimpl(optionalhook=True)
def pytest_setup_options():
    if not sys.platform.startswith("linux"):
        return None

    options = ChromeOptions()
    options.add_argument("--enable-webgl")
    options.add_argument("--ignore-gpu-blocklist")
    options.add_argument("--use-gl=angle")
    options.add_argument("--use-angle=swiftshader")
    options.add_argument("--enable-unsafe-swiftshader")
    return options

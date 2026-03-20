import pytest
from appium import webdriver
from appium.options.android.uiautomator2.base import UiAutomator2Options

@pytest.fixture(scope="session")
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"
    options.app_package = "com.servecon.ls1"
    options.app_activity = ".MainActivity"
    options.no_reset = False
    options.auto_grant_permissions = True
    options.uiautomator2_server_launch_timeout = 60000
    options.uiautomator2_server_install_timeout = 60000
    options.adb_exec_timeout = 60000
    options.settings_app_start_timeout = 60000
    options.force_app_launch = True

    drv = webdriver.Remote(
        command_executor="http://127.0.0.1:4723",
        options=options
    )
    yield drv
    drv.quit()
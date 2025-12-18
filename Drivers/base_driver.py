# base/base_driver.py
import json
import os
from Appium import webdriver
from selenium.common.exceptions import WebDriverException
import time

class BaseDriver:
    def __init__(self, config_path="config/capabilities.json", server_url="http://127.0.0.1:4723"):
        self.config_path = config_path
        self.server_url = server_url
        self.driver = None

    def _load_caps(self):
        p = os.path.abspath(self.config_path)
        if not os.path.exists(p):
            raise FileNotFoundError(f"Capabilities file not found: {p}")
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)

    def start_driver(self):
        caps = self._load_caps()
        try:
            self.driver = webdriver.Remote(command_executor=self.server_url, desired_capabilities=caps)
            # wait for window to appear
            time.sleep(2)
            return self.driver
        except WebDriverException as ex:
            raise RuntimeError(f"Failed to start WinAppDriver session: {ex}")

    def stop_driver(self):
        if self.driver:
            try:
                self.driver.quit()
            except Exception:
                pass
            self.driver = None

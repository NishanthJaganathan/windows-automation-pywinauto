from pages.base_page import BasePage

class HomePage(BasePage):
    # Update these using Inspect.exe
    PLAY_BTN = {"auto_id": "PlayButton", "control_type": "Button"}
    SETTINGS_BTN = {"auto_id": "SettingsButton", "control_type": "Button"}

    def click_play(self):
        self.click(self.PLAY_BTN)

    def open_settings(self):
        self.click(self.SETTINGS_BTN)

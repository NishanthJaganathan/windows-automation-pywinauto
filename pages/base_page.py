from pywinauto.application import Application

class BasePage:
    def __init__(self, app: Application, window):
        self.app = app
        self.window = window

    def click(self, locator):
        ctrl = self.window.child_window(**locator)
        ctrl.wait("enabled", timeout=10)
        ctrl.click_input()

    def exists(self, locator):
        try:
            ctrl = self.window.child_window(**locator)
            ctrl.wait("exists visible", timeout=5)
            return True
        except:
            return False

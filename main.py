from pywinauto import Application, Desktop
from pywinauto.keyboard import send_keys
import time

# Optional: open Windows Start menu and search for OMEN
send_keys('{VK_LWIN}')
time.sleep(1)
send_keys('OMEN')
time.sleep(1)
send_keys('{ENTER}')
time.sleep(5)  # wait for app to launch

# Start and connect to the app
app = Application(backend="uia").start(r"C:\Program Files\HP\Omen Gaming Hub\OmenGamingHub.exe")
window = app.window(title_re=".*OMEN.*")
window.wait("visible", timeout=15)
window.maximize()

# Example: click a button using Inspect.exe properties
try:
    play_btn = window.child_window(auto_id="PlayButton", control_type="Button")
    play_btn.click_input()
    print("Play button clicked!")
except Exception as e:
    print("Play button not found:", e)

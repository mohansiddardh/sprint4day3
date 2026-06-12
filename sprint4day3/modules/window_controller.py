import pygetwindow as gw
import pyautogui

class WindowController:

    def maximize(self):
        win = gw.getActiveWindow()
        if win:
            win.maximize()

    def minimize(self):
        win = gw.getActiveWindow()
        if win:
            win.minimize()

    def restore(self):
        win = gw.getActiveWindow()
        if win:
            win.restore()

    def switch_window(self):
        pyautogui.hotkey("alt", "tab")

    def close_window(self):
        pyautogui.hotkey("alt", "f4")
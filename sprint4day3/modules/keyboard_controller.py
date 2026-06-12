import pyautogui


class KeyboardController:

    def copy(self):

        pyautogui.hotkey("ctrl", "c")
        print("Copy")

    def paste(self):

        pyautogui.hotkey("ctrl", "v")
        print("Paste")

    def save(self):

        pyautogui.hotkey("ctrl", "s")
        print("Save")

    def undo(self):

        pyautogui.hotkey("ctrl", "z")
        print("Undo")

    def redo(self):

        pyautogui.hotkey("ctrl", "y")
        print("Redo")

    def select_all(self):

        pyautogui.hotkey("ctrl", "a")
        print("Select All")

    def alt_tab(self):

        pyautogui.hotkey("alt", "tab")
        print("Switch Window")
import pyautogui


class MouseController:

    def left_click(self):

        pyautogui.click()
        print("Left Click")

    def right_click(self):

        pyautogui.rightClick()
        print("Right Click")

    def double_click(self):

        pyautogui.doubleClick()
        print("Double Click")

    def scroll_up(self):

        pyautogui.scroll(500)
        print("Scroll Up")

    def scroll_down(self):

        pyautogui.scroll(-500)
        print("Scroll Down")

    def drag_drop(self):

        pyautogui.dragRel(200, 0, duration=1)
        print("Drag Drop")
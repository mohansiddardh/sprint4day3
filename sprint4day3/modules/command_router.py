from modules.mouse_controller import MouseController
from modules.keyboard_controller import KeyboardController
from modules.window_controller import WindowController
from modules.logger import AutomationLogger

class CommandRouter:

    def __init__(self):

        self.mouse = MouseController()
        self.keyboard = KeyboardController()
        self.window = WindowController()
        self.logger = AutomationLogger()

    def execute(self, command):

        cmd = command.lower()

        actions = {

            "push": (
                self.mouse.left_click,
                "Left Click"
            ),

            "drop": (
                self.mouse.right_click,
                "Right Click"
            ),

            "pull": (
                self.mouse.double_click,
                "Double Click"
            ),

            "lift": (
                self.mouse.scroll_up,
                "Scroll Up"
            ),

            "lower": (
                self.mouse.scroll_down,
                "Scroll Down"
            ),

            "blink": (
                self.keyboard.copy,
                "Copy"
            ),

            "focus": (
                self.keyboard.save,
                "Save"
            ),

            "paste": (
                self.keyboard.paste,
                "Paste"
            ),

            "undo": (
                self.keyboard.undo,
                "Undo"
            ),

            "redo": (
                self.keyboard.redo,
                "Redo"
            ),

            "select": (
                self.keyboard.select_all,
                "Select All"
            ),

            "switch": (
                self.keyboard.alt_tab,
                "Alt Tab"
            ),

            "maximize": (
                self.window.maximize,
                "Maximize Window"
            ),

            "minimize": (
                self.window.minimize,
                "Minimize Window"
            ),

            "restore": (
                self.window.restore,
                "Restore Window"
            ),

            "close": (
                self.window.close,
                "Close Window"
            )
        }

        if cmd in actions:

            func, text = actions[cmd]

            func()

            self.logger.log(text)

            print(text)

        else:

            print("Unknown Command")
from datetime import datetime

class AutomationLogger:

    def log(self, command):

        with open(
            "command_history.log",
            "a"
        ) as f:

            f.write(
                f"{datetime.now()} : {command}\n"
            )
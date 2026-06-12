class ChatBot:

    def ask(
        self,
        command
    ):

        cmd = command.lower()

        if "notepad" in cmd:
            return "Open Notepad"

        if "chrome" in cmd:
            return "Open Chrome"

        if "save" in cmd:
            return "Save File"

        return "Unknown Command"
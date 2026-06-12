import json
import random

class BCIProcessor:

    def __init__(self):

        with open(
            "../data/all_bci_commands_128hz.json",
            "r"
        ) as f:

            self.commands = json.load(f)

    def get_command(self):

        sample = random.choice(self.commands)

        return sample["command"]
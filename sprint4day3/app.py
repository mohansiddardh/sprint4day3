from modules.command_router import CommandRouter

router = CommandRouter()

print("BCI Desktop Automation System")

while True:

    cmd = input(
        "\nEEG Command (Push/Drop/Pull/Lift/Blink/Focus/Neutral/q): "
    )

    if cmd.lower() == "q":
        break

    router.execute(cmd)
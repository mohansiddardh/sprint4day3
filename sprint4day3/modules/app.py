from modules.command_router import CommandRouter


def main():
    router = CommandRouter()

    while True:
        cmd = input("EEG Command (Push/Drop/Neutral/q): ")

        if cmd.lower() == "q":
            break

        router.execute_eeg(cmd)


if __name__ == "__main__":
    main()
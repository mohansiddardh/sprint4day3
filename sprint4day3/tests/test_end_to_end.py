from modules.command_router import CommandRouter


def test_router():

    router = CommandRouter()

    assert router is not None
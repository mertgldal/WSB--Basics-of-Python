"""Task: S1_MC_02 — command router with match/case."""


def run_command(cmd: str) -> str:
    match cmd:
        case "start":
            return "STARTING"
        case "stop":
            return "STOPPING"
        case "status":
            return "STATUS: OK"
        case _:
            return "UNKNOWN_COMMAND"


def main() -> None:
    for command in ["start", "stop", "status", "restart", ""]:
        print(f"run_command({command!r}) -> {run_command(command)}")


if __name__ == "__main__":
    main()

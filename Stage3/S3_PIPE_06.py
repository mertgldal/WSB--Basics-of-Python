"""Task: S3_PIPE_06 — safe pipeline wrapper."""

from typing import Any, Callable


def pipe_safe(*fns: Callable[[Any], Any]) -> Callable[[Any], dict[str, Any]]:
    def runner(value: Any) -> dict[str, Any]:
        current = value
        for fn in fns:
            try:
                current = fn(current)
            except Exception as exc:  # noqa: BLE001 - explicit safety net for this exercise
                return {"ok": False, "error": str(exc)}
        return {"ok": True, "value": current}

    return runner


def main() -> None:
    increment = lambda x: x + 1

    def explode(x: int) -> int:
        if x > 5:
            raise ValueError("boom")
        return x

    safe_pipeline = pipe_safe(increment, explode, increment)
    print("Safe with 3:", safe_pipeline(3))
    print("Safe with 10:", safe_pipeline(10))


if __name__ == "__main__":
    main()

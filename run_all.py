"""Execute every exercise module across Stage folders."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
STAGE_DIRS = [BASE_DIR / "Stage1", BASE_DIR / "Stage2", BASE_DIR / "Stage3"]


def find_python_files() -> list[Path]:
	files: list[Path] = []
	for stage_dir in STAGE_DIRS:
		for path in sorted(stage_dir.glob("*.py")):
			files.append(path)
	return files


def run_file(path: Path) -> int:
	print(f"\n=== Running {path.relative_to(BASE_DIR)} ===")
	result = subprocess.run([sys.executable, str(path)], check=False)
	return result.returncode


def main() -> None:
	failed: list[tuple[Path, int]] = []
	for file in find_python_files():
		exit_code = run_file(file)
		if exit_code != 0:
			failed.append((file, exit_code))

	if failed:
		print("\nFailures detected:")
		for file, exit_code in failed:
			print(f"- {file.relative_to(BASE_DIR)} (exit code {exit_code})")
		raise SystemExit(1)

	print("\nAll scripts finished successfully.")


if __name__ == "__main__":
	main()

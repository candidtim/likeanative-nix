# likeanative

AI spelling/grammar corrector that runs as a Linux system tray icon. Single-file codebase.

## Commands

```
uv sync          # install deps into .venv
uv run likeanative --lang French   # run the app
./check.sh       # full check: pytest → ruff format → ruff imports → ty
```

Individual checks:
```
uv run pytest
uv run ruff format --check
uv run ruff check --extend-select=I
uv run ty check
```

## Architecture

Everything lives in `likeanative/main.py`. Entry point is the `main` click command wired via `project.scripts`. The app creates a `pystray` tray icon; clicking it sends the clipboard text to an OpenAI-compatible API and replaces the clipboard with the corrected result.

## Requirements

- Python >= 3.14 (enforced by `pyproject.toml`)
- System libs: `python3-gobject`, `libayatana-appindicator-gtk3` (e.g., `dnf install python3-gobject libayatana-appindicator-gtk3` on Fedora)
- `OPENAI_API_KEY` env var or `--api-key` / `--base-url` CLI flags
- Hardcoded font path `/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf` — falls back to default if missing

## Quirks

- The tray icon uses PIL/Pillow for icon rendering — Pillow is an implicit dependency via pystray but not listed in `pyproject.toml`.

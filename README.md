# Like a native

AI spelling and grammar corrector. Improves phrasing with minimal style
alterations. Runs in your Linux desktop system tray.

For a macOS app see https://github.com/candidtim/LikeANative/ .

## Status

Stable. Not distributed. Install and run from source.

## Pre-requisites

- [OpenAI API key](https://platform.openai.com/account/api-keys) or an access
  to other OpenAI-compatible API

- python3-gobject and ayatana-appindicator system libraries; for example, in Fedora:

    dnf install python3-gobject libayatana-appindicator-gtk3

## Build

    uv venv --system-site-packages
    uv sync

## Usage

The application is runs as an AppIndicator (a.k.a. an icon in the system tray).
Click the icon to correct the text in the clipboard (corrected text replaces
the source text directly in the clipboard). Basis use case is: write text, copy
to clipboard, click the app icon, wait for corrections to be applied, paste the
corrected text.

AI can make mistakes, verify outputs before hitting "Enter" in Slack.

With OpenAI API:

    export OPENAI_API_KEY=sk-...
    uv run likeanative --lang French

With a local OpenAI-compatible server:

    uv run likeanative --lang French \
      --base-url http://127.0.0.1:8080/v1 \
      --api-key "my-api-key-if-any" \
      --model gemma-4-26B-A4B-it-UD-Q4_K_XL

See `--help` for more details.

## License

MIT License

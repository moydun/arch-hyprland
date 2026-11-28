#!/usr/bin/env python3
import json
import subprocess
import time


def hyprctl(*args):
    return subprocess.run(
        ["hyprctl", *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout


def toggle_quake():
    subprocess.run(
        ["hyprctl", "eval", 'hl.dispatch(hl.dsp.workspace.toggle_special("quake"))'],
        check=True,
        capture_output=True,
        text=True,
    )


def quake_client():
    clients = json.loads(hyprctl("clients", "-j"))
    return next((client for client in clients if client.get("class") == "quake-terminal"), None)


def main():
    client = quake_client()
    if client:
        toggle_quake()
        return

    subprocess.Popen(["kitty", "--class", "quake-terminal", "--title", "Spectral Console"])
    for _ in range(50):
        time.sleep(0.1)
        client = quake_client()
        if client:
            toggle_quake()
            return

    subprocess.run(["notify-send", "Quake terminal", "Kitty did not appear in Hyprland clients."], check=False)


if __name__ == "__main__":
    main()

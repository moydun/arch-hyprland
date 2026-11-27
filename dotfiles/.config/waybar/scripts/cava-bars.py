#!/usr/bin/env python3
import json
import os
import subprocess
import time

BLOCKS = "▁▂▃▄▅▆▇█"
COLORS = ("#67e8f9", "#6ea8fe", "#a855f7", "#c084fc", "#d946ef", "#ff5c8a", "#ffb86c", "#7cffb2")
CONFIG = os.path.expanduser("~/.config/cava/config")


def emit(text, tooltip=""):
    print(json.dumps({"text": text, "tooltip": tooltip}), flush=True)


def run_cava():
    process = subprocess.Popen(
        ["cava", "-p", CONFIG],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
        bufsize=1,
    )
    try:
        if process.stdout is None:
            return
        for line in process.stdout:
            try:
                levels = [int(value) for value in line.split()]
            except ValueError:
                continue
            if levels:
                bars = "".join(
                    f'<span foreground="{COLORS[max(0, min(7, level))]}">{BLOCKS[max(0, min(7, level))]}</span>'
                    for level in levels[:18]
                )
                emit(bars, "CAVA audio visualizer")
    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=1)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()


def main():
    while True:
        try:
            run_cava()
        except (BrokenPipeError, KeyboardInterrupt):
            return
        except OSError as error:
            emit("CAVA unavailable", str(error))
        time.sleep(2)


if __name__ == "__main__":
    main()

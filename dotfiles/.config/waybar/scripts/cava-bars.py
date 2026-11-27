#!/usr/bin/env python3
import os
import subprocess
import time

BLOCKS = "▁▂▃▄▅▆▇█"
CONFIG = os.path.expanduser("~/.config/cava/config")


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
                bars = "".join(BLOCKS[max(0, min(7, level))] for level in levels[:18])
                print(bars, flush=True)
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
        except OSError:
            print("CAVA unavailable", flush=True)
        time.sleep(2)


if __name__ == "__main__":
    main()

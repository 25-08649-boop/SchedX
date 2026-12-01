"""
PT 101 Final Project - Topic 1: CPU Scheduling Simulator
Algorithms: FCFS, SJF (non-preemptive), SRTF (preemptive), Priority (preemptive / non-preemptive)

Run GUI : python main.py
Run CLI : python main.py --cli
"""
import sys
from cli import cli

if __name__ == "__main__":
    if "--cli" in sys.argv:
        cli()
    else:
        try:
            from gui import gui
            gui()
        except Exception as ex:  # e.g. no display / tkinter missing
            print(f"GUI unavailable ({ex}); starting console mode.")
            cli()

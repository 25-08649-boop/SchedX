"""Console interface."""
from common import Process
from scheduler import ALGOS
from report import report, compare_text


def ask_int(prompt, minimum=0):
    while True:
        try:
            v = int(input(prompt))
            if v >= minimum:
                return v
        except ValueError:
            pass
        print(f"  Please enter a whole number >= {minimum}.")


def enter_processes():
    procs = []
    n = ask_int("Enter Number of Processes: ", 1)
    seen = set()
    for i in range(n):
        while True:
            pid = input(f"  Process {i+1} ID: ").strip() or f"P{i+1}"
            if pid not in seen:
                break
            print("  Duplicate ID.")
        seen.add(pid)
        at = ask_int("    Arrival Time: ", 0)
        bt = ask_int("    Burst Time  : ", 1)
        pr = ask_int("    Priority (lower = higher): ", 0)
        procs.append(Process(pid, at, bt, pr))
    return procs


def cli():
    procs = []
    while True:
        print("\n" + "=" * 36 + "\nCPU SCHEDULING SIMULATOR\n" + "=" * 36)
        print("1. FCFS\n2. SJF\n3. SRTF\n4. Priority\n5. Compare Algorithms\n"
              "6. Enter / Change Processes\n7. Exit")
        c = input("\nSelect: ").strip()
        if c == "7":
            return
        if c not in {"1", "2", "3", "4", "5", "6"}:
            print("Invalid choice.")
            continue
        if c == "6" or not procs:
            procs = enter_processes()
            if c == "6":
                continue
        if c in {"1", "2", "3", "4"}:
            algo = ALGOS[int(c) - 1]
            pre = False
            if algo == "Priority":
                pre = input("Preemptive? (y/n): ").strip().lower() == "y"
            print("\n" + report(procs, algo, pre))
        else:
            pre = input("Priority preemptive? (y/n): ").strip().lower() == "y"
            print("\n" + compare_text(procs, pre))
            for a in ALGOS:
                print("\n" + report(procs, a, pre))

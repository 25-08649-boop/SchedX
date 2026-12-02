"""Single entry point that dispatches to the individual algorithm modules."""
import fcfs, sjf, srtf, priority

ALGOS = ["FCFS", "SJF", "SRTF", "Priority"]


def simulate(procs, algo, preemptive=False):
    if algo == "FCFS":
        return fcfs.simulate(procs)
    if algo == "SJF":
        return sjf.simulate(procs)
    if algo == "SRTF":
        return srtf.simulate(procs)
    if algo == "Priority":
        return priority.simulate(procs, preemptive)
    raise ValueError(f"Unknown algorithm: {algo}")


def title(algo, preemptive=False):
    if algo == "Priority":
        return priority.title(preemptive)
    return {"FCFS": fcfs.TITLE, "SJF": sjf.TITLE, "SRTF": srtf.TITLE}[algo]

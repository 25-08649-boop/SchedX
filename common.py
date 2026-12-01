"""Shared building blocks used by every scheduling algorithm.

Conventions
  - Lower priority number = higher priority.
  - Tie-breaking (all algorithms): earlier arrival time, then order of entry.
  - CT = completion time, TAT = CT - AT, WT = TAT - BT, RT = first start - AT.
"""
from dataclasses import dataclass


@dataclass
class Process:
    pid: str
    at: int
    bt: int
    pr: int = 0


def validate(procs):
    """Raise ValueError with a readable message if the input is invalid."""
    if not procs:
        raise ValueError("Enter at least one process.")
    seen = set()
    for p in procs:
        if not p.pid or p.pid in seen:
            raise ValueError(f"Process ID '{p.pid}' is empty or duplicated.")
        seen.add(p.pid)
        if p.at < 0:
            raise ValueError(f"{p.pid}: arrival time must be >= 0.")
        if p.bt <= 0:
            raise ValueError(f"{p.pid}: burst time must be > 0.")
        if p.pr < 0:
            raise ValueError(f"{p.pid}: priority must be >= 0.")


def add_segment(segs, label, start, end):
    """Append a Gantt segment, merging it with the previous one if contiguous."""
    if segs and segs[-1][0] == label and segs[-1][2] == start:
        segs[-1] = (label, segs[-1][1], end)
    else:
        segs.append((label, start, end))


def build_results(procs, ct, first):
    """Turn completion/first-start times into the per-process result table."""
    res = {}
    for p in procs:
        tat = ct[p.pid] - p.at
        res[p.pid] = dict(at=p.at, bt=p.bt, pr=p.pr, ct=ct[p.pid], tat=tat,
                          wt=tat - p.bt, rt=first[p.pid] - p.at)
    return res


def averages(res):
    n = len(res)
    return {k: sum(r[k] for r in res.values()) / n for k in ("tat", "wt", "rt")}


def gantt_text(segs):
    top, bot = "|", ""
    for label, s, _ in segs:
        cell = f" {label} "
        bot += str(s).ljust(len(cell) + 1)
        top += cell + "|"
    return top + "\n" + bot + str(segs[-1][2])

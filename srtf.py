"""Shortest Remaining Time First (preemptive SJF)."""
from common import validate, add_segment, build_results

NAME = "SRTF"
TITLE = "Shortest Remaining Time First (SRTF, Preemptive)"


def simulate(procs):
    """Return (segments, results). Re-evaluates the shortest remaining time every tick."""
    validate(procs)
    order = {p.pid: i for i, p in enumerate(procs)}

    rem = {p.pid: p.bt for p in procs}
    segs, first, ct, time = [], {}, {}, 0
    while len(ct) < len(procs):
        ready = [p for p in procs if p.pid not in ct and p.at <= time]
        if not ready:
            nxt = min(p.at for p in procs if p.pid not in ct)
            add_segment(segs, "Idle", time, nxt)
            time = nxt
            continue
        p = min(ready, key=lambda q: (rem[q.pid], q.at, order[q.pid]))
        first.setdefault(p.pid, time)
        add_segment(segs, p.pid, time, time + 1)
        time += 1
        rem[p.pid] -= 1
        if rem[p.pid] == 0:
            ct[p.pid] = time
    return segs, build_results(procs, ct, first)

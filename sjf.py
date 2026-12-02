"""Shortest Job First (non-preemptive)."""
from common import validate, add_segment, build_results

NAME = "SJF"
TITLE = "Shortest Job First (SJF, Non-Preemptive)"


def simulate(procs):
    """Return (segments, results). Picks the shortest burst among arrived processes."""
    validate(procs)
    order = {p.pid: i for i, p in enumerate(procs)}

    segs, first, ct, time = [], {}, {}, 0
    while len(ct) < len(procs):
        ready = [p for p in procs if p.pid not in ct and p.at <= time]
        if not ready:
            nxt = min(p.at for p in procs if p.pid not in ct)
            add_segment(segs, "Idle", time, nxt)
            time = nxt
            continue
        p = min(ready, key=lambda q: (q.bt, q.at, order[q.pid]))
        first[p.pid] = time
        add_segment(segs, p.pid, time, time + p.bt)
        time += p.bt
        ct[p.pid] = time
    return segs, build_results(procs, ct, first)

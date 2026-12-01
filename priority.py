"""Priority scheduling (preemptive or non-preemptive). Lower number = higher priority."""
from common import validate, add_segment, build_results

NAME = "Priority"


def title(preemptive=False):
    return "Priority (" + ("Preemptive" if preemptive else "Non-Preemptive") + ")"


def simulate(procs, preemptive=False):
    """Return (segments, results)."""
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
        p = min(ready, key=lambda q: (q.pr, q.at, order[q.pid]))
        first.setdefault(p.pid, time)
        run = 1 if preemptive else rem[p.pid]
        add_segment(segs, p.pid, time, time + run)
        time += run
        rem[p.pid] -= run
        if rem[p.pid] == 0:
            ct[p.pid] = time
    return segs, build_results(procs, ct, first)

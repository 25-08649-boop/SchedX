"""First-Come First-Served (non-preemptive)."""
from common import validate, add_segment, build_results

NAME = "FCFS"
TITLE = "First-Come First-Served (FCFS)"


def simulate(procs):
    """Return (segments, results). Runs processes in order of arrival."""
    validate(procs)
    order = {p.pid: i for i, p in enumerate(procs)}
    queue = sorted(procs, key=lambda p: (p.at, order[p.pid]))

    segs, first, ct, time = [], {}, {}, 0
    for p in queue:
        if time < p.at:                       # CPU idle until it arrives
            add_segment(segs, "Idle", time, p.at)
            time = p.at
        first[p.pid] = time
        add_segment(segs, p.pid, time, time + p.bt)
        time += p.bt
        ct[p.pid] = time
    return segs, build_results(procs, ct, first)

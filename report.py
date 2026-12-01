"""Text reports (used by the CLI and the GUI's summary box)."""
from common import averages, gantt_text
from scheduler import ALGOS, simulate, title


def report(procs, algo, preemptive=False):
    segs, res = simulate(procs, algo, preemptive)
    avg = averages(res)
    out = [f"CPU SCHEDULING - {title(algo, preemptive).upper()}", "",
           "Gantt Chart / Timeline", gantt_text(segs), "",
           f"{'Process':<8}{'AT':>4}{'BT':>4}{'PR':>4}{'CT':>5}{'TAT':>5}{'WT':>5}{'RT':>5}"]
    for p in procs:
        r = res[p.pid]
        out.append(f"{p.pid:<8}{r['at']:>4}{r['bt']:>4}{r['pr']:>4}{r['ct']:>5}"
                   f"{r['tat']:>5}{r['wt']:>5}{r['rt']:>5}")
    out += ["", f"Average Turnaround Time: {avg['tat']:.2f}",
            f"Average Waiting Time   : {avg['wt']:.2f}",
            f"Average Response Time  : {avg['rt']:.2f}"]
    return "\n".join(out)


def compare_text(procs, priority_preemptive=False):
    rows = []
    for a in ALGOS:
        _, res = simulate(procs, a, priority_preemptive)
        rows.append((title(a, priority_preemptive) if a == "Priority" else a, averages(res)))
    out = ["ALGORITHM COMPARISON", "",
           f"{'Algorithm':<28}{'Avg TAT':>9}{'Avg WT':>9}{'Avg RT':>9}"]
    for name, a in rows:
        out.append(f"{name:<28}{a['tat']:>9.2f}{a['wt']:>9.2f}{a['rt']:>9.2f}")
    best_wt = min(rows, key=lambda r: r[1]["wt"])
    best_rt = min(rows, key=lambda r: r[1]["rt"])
    out += ["", f"Lowest average waiting time : {best_wt[0]} ({best_wt[1]['wt']:.2f})",
            f"Lowest average response time: {best_rt[0]} ({best_rt[1]['rt']:.2f})",
            "Note: SRTF is provably optimal for average waiting time; FCFS is simplest "
            "but suffers the convoy effect; Priority may starve low-priority processes."]
    return "\n".join(out)

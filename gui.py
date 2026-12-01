"""Tkinter graphical interface."""
from common import Process, validate, averages, gantt_text
from scheduler import ALGOS, simulate, title
from report import compare_text

COLORS = ["#8ecae6", "#b7e4c7", "#ffd6a5", "#cdb4db", "#ffadad", "#fdffb6",
          "#a0c4ff", "#caffbf", "#ffc6ff", "#bdb2ff"]


def gui():
    import tkinter as tk
    from tkinter import ttk, messagebox

    root = tk.Tk()
    root.title("CPU Scheduling Simulator - PT 101")
    root.geometry("900x720")

    left = ttk.LabelFrame(root, text="Process Information")
    left.pack(fill="x", padx=10, pady=8)
    for c, h in enumerate(["PID", "Arrival", "Burst", "Priority"]):
        ttk.Label(left, text=h, font=("", 9, "bold")).grid(row=0, column=c, padx=6)
    rows = []

    def add_row(vals=None):
        r = len(rows) + 1
        vals = vals or (f"P{r}", "0", "1", "1")
        ents = []
        for c, v in enumerate(vals):
            e = ttk.Entry(left, width=9)
            e.insert(0, v)
            e.grid(row=r, column=c, padx=4, pady=1)
            ents.append(e)
        rows.append(ents)

    def del_row():
        if rows:
            for e in rows.pop():
                e.destroy()

    for v in [("P1", "0", "8", "3"), ("P2", "1", "4", "1"),
              ("P3", "2", "9", "4"), ("P4", "3", "5", "2")]:
        add_row(v)

    ctl = ttk.Frame(root)
    ctl.pack(fill="x", padx=10)
    ttk.Button(ctl, text="+ Add Process", command=add_row).pack(side="left", padx=3)
    ttk.Button(ctl, text="- Remove Last", command=del_row).pack(side="left", padx=3)
    ttk.Label(ctl, text="  Algorithm:").pack(side="left")
    algo_var = tk.StringVar(value="FCFS")
    ttk.Combobox(ctl, textvariable=algo_var, values=ALGOS + ["Compare All"],
                 state="readonly", width=12).pack(side="left", padx=3)
    pre_var = tk.BooleanVar()
    ttk.Checkbutton(ctl, text="Priority preemptive", variable=pre_var).pack(side="left", padx=6)

    canvas = tk.Canvas(root, height=110, bg="white", highlightthickness=1)
    tree = ttk.Treeview(root, columns=("pid", "at", "bt", "pr", "ct", "tat", "wt", "rt"),
                        show="headings", height=7)
    for c, h in zip(tree["columns"], ["Process", "AT", "BT", "Priority", "CT", "TAT", "WT", "RT"]):
        tree.heading(c, text=h)
        tree.column(c, width=80, anchor="center")
    summary = tk.Text(root, height=11, font=("Courier", 10))

    def read():
        procs = []
        for e in rows:
            try:
                procs.append(Process(e[0].get().strip(), int(e[1].get()),
                                     int(e[2].get()), int(e[3].get())))
            except ValueError:
                raise ValueError("Arrival, burst and priority must be whole numbers.")
        return procs

    def draw(segs):
        canvas.delete("all")
        total = segs[-1][2]
        w = max(canvas.winfo_width(), 600) - 40
        scale = w / total
        ids = {}
        for label, s, e in segs:
            x0, x1 = 20 + s * scale, 20 + e * scale
            color = "#dddddd" if label == "Idle" else ids.setdefault(label, COLORS[len(ids) % len(COLORS)])
            canvas.create_rectangle(x0, 25, x1, 70, fill=color, outline="black")
            canvas.create_text((x0 + x1) / 2, 47, text=label)
            canvas.create_text(x0, 82, text=str(s))
        canvas.create_text(20 + total * scale, 82, text=str(total))

    def run():
        try:
            procs = read()
            validate(procs)
            summary.delete("1.0", "end")
            tree.delete(*tree.get_children())
            if algo_var.get() == "Compare All":
                summary.insert("end", compare_text(procs, pre_var.get()))
                return
            a, pre = algo_var.get(), pre_var.get()
            segs, res = simulate(procs, a, pre)
            draw(segs)
            for p in procs:
                r = res[p.pid]
                tree.insert("", "end", values=(p.pid, r["at"], r["bt"], r["pr"],
                                               r["ct"], r["tat"], r["wt"], r["rt"]))
            av = averages(res)
            summary.insert("end", f"{title(a, pre)}\n\nGantt:\n{gantt_text(segs)}\n\n"
                           f"Average TAT: {av['tat']:.2f}\nAverage WT : {av['wt']:.2f}\n"
                           f"Average RT : {av['rt']:.2f}")
        except ValueError as ex:
            messagebox.showerror("Invalid input", str(ex))

    ttk.Button(ctl, text="▶ Run Simulation", command=run).pack(side="right", padx=3)
    ttk.Label(root, text="Gantt Chart", font=("", 10, "bold")).pack(anchor="w", padx=10, pady=(8, 0))
    canvas.pack(fill="x", padx=10)
    tree.pack(fill="x", padx=10, pady=6)
    summary.pack(fill="both", expand=True, padx=10, pady=(0, 10))
    root.mainloop()

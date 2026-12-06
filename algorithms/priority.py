def priority(at, bt, pr, preemptive):
    n = len(at)
    pid = ["P" + str(i + 1) for i in range(n)]

    ct = [0] * n
    tat = [0] * n
    wt = [0] * n
    rt = bt.copy()
    done = [False] * n

    time = 0
    completed = 0
    gantt = []

    if not preemptive:
        while completed < n:
            idx = -1
            for i in range(n):
                if not done[i] and at[i] <= time:
                    if idx == -1 or pr[i] < pr[idx] or (pr[i] == pr[idx] and at[i] < at[idx]):
                        idx = i

            if idx == -1:
                next_time = min(at[i] for i in range(n) if not done[i])
                gantt.append(["Idle", time, next_time])
                time = next_time
            else:
                gantt.append([pid[idx], time, time + bt[idx]])
                time = time + bt[idx]
                ct[idx] = time
                done[idx] = True
                completed = completed + 1

    else:
        while completed < n:
            idx = -1
            for i in range(n):
                if rt[i] > 0 and at[i] <= time:
                    if idx == -1 or pr[i] < pr[idx] or (pr[i] == pr[idx] and at[i] < at[idx]):
                        idx = i

            if idx == -1:
                name = "Idle"
            else:
                name = pid[idx]

            if len(gantt) > 0 and gantt[-1][0] == name:
                gantt[-1][2] = time + 1
            else:
                gantt.append([name, time, time + 1])

            time = time + 1

            if idx != -1:
                rt[idx] = rt[idx] - 1
                if rt[idx] == 0:
                    ct[idx] = time
                    completed = completed + 1

    for i in range(n):
        tat[i] = ct[i] - at[i]
        wt[i] = tat[i] - bt[i]

    return gantt, ct, tat, wt


if __name__ == "__main__":
    n = int(input("Enter number of processes: "))

    pid = []
    at = []
    bt = []
    pr = []

    for i in range(n):
        print("\nProcess P" + str(i + 1))
        pid.append("P" + str(i + 1))
        at.append(int(input("Arrival Time: ")))
        bt.append(int(input("Burst Time: ")))
        pr.append(int(input("Priority: ")))

    print("\nNote: Lower number means higher priority")
    print("\n1. Non-Preemptive Priority")
    print("2. Preemptive Priority")
    choice = int(input("Enter your choice: "))

    while choice != 1 and choice != 2:
        choice = int(input("Invalid choice, enter 1 or 2: "))

    gantt, ct, tat, wt = priority(at, bt, pr, choice == 2)

    print("\nGantt Chart:")
    line = "|"
    for g in gantt:
        line = line + "  " + g[0] + "  |"
    print(line)

    timeline = str(gantt[0][1])
    for g in gantt:
        space = len(g[0]) + 5
        timeline = timeline + str(g[2]).rjust(space)
    print(timeline)

    print("\nProcess\tAT\tBT\tPR\tCT\tTAT\tWT")
    for i in range(n):
        print(pid[i], "\t", at[i], "\t", bt[i], "\t", pr[i], "\t", ct[i], "\t", tat[i], "\t", wt[i])

    total_wt = 0
    total_tat = 0
    for i in range(n):
        total_wt = total_wt + wt[i]
        total_tat = total_tat + tat[i]

    print("\nAverage Waiting Time =", round(total_wt / n, 2))
    print("Average Turnaround Time =", round(total_tat / n, 2))
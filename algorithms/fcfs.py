def fcfs(at, bt):
    n = len(at)
    pid = ["P" + str(i + 1) for i in range(n)]
    order = sorted(range(n), key=lambda i: (at[i], i))

    ct = [0] * n
    tat = [0] * n
    wt = [0] * n

    time = 0
    gantt = []

    for i in order:
        if time < at[i]:
            gantt.append(("Idle", time, at[i]))
            time = at[i]
        start = time
        time = time + bt[i]
        gantt.append((pid[i], start, time))
        ct[i] = time
        tat[i] = ct[i] - at[i]
        wt[i] = tat[i] - bt[i]

    return gantt, ct, tat, wt


if __name__ == "__main__":
    n = int(input("Enter number of processes: "))

    pid = []
    at = []
    bt = []

    for i in range(n):
        print("\nProcess P" + str(i + 1))
        pid.append("P" + str(i + 1))
        at.append(int(input("Arrival Time: ")))
        bt.append(int(input("Burst Time: ")))

    gantt, ct, tat, wt = fcfs(at, bt)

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

    print("\nProcess\tAT\tBT\tCT\tTAT\tWT")
    for i in range(n):
        print(pid[i], "\t", at[i], "\t", bt[i], "\t", ct[i], "\t", tat[i], "\t", wt[i])

    total_wt = 0
    total_tat = 0
    for i in range(n):
        total_wt = total_wt + wt[i]
        total_tat = total_tat + tat[i]

    print("\nAverage Waiting Time =", round(total_wt / n, 2))
    print("Average Turnaround Time =", round(total_tat / n, 2))
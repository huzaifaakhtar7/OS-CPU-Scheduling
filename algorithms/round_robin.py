def round_robin(at, bt, tq):
    n = len(at)
    pid = ["P" + str(i + 1) for i in range(n)]
    order = sorted(range(n), key=lambda i: (at[i], i))

    ct = [0] * n
    tat = [0] * n
    wt = [0] * n
    rt = bt.copy()

    queue = []
    time = 0
    completed = 0
    j = 0
    gantt = []

    while completed < n:
        while j < n and at[order[j]] <= time:
            queue.append(order[j])
            j = j + 1

        if len(queue) == 0:
            next_time = at[order[j]]
            gantt.append(["Idle", time, next_time])
            time = next_time
            continue

        idx = queue.pop(0)
        run = min(tq, rt[idx])
        start = time
        time = time + run
        rt[idx] = rt[idx] - run

        if len(gantt) > 0 and gantt[-1][0] == pid[idx]:
            gantt[-1][2] = time
        else:
            gantt.append([pid[idx], start, time])

        while j < n and at[order[j]] <= time:
            queue.append(order[j])
            j = j + 1

        if rt[idx] > 0:
            queue.append(idx)
        else:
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

    for i in range(n):
        print("\nProcess P" + str(i + 1))
        pid.append("P" + str(i + 1))
        at.append(int(input("Arrival Time: ")))
        bt.append(int(input("Burst Time: ")))

    tq = int(input("\nEnter Time Quantum: "))

    while tq <= 0:
        tq = int(input("Time Quantum must be greater than 0: "))

    gantt, ct, tat, wt = round_robin(at, bt, tq)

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
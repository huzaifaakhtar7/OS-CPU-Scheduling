# ⚙️ CPU Scheduling Simulator

An interactive simulator for the four classic CPU scheduling algorithms of an Operating System. Each algorithm can be run from the console, or through a web dashboard built with **Streamlit**. The dashboard shows a Gantt chart, the process table and averages, and a side-by-side comparison of all algorithms.

![App Screenshot](screenshots/app.png)

---

## 📚 Algorithms

| Algorithm | Type | Input Required |
|---|---|---|
| **FCFS** (First Come First Served) | Non-Preemptive | Arrival Time, Burst Time |
| **SJF** (Shortest Job First) | Non-Preemptive **and** Preemptive (SRTF) | Arrival Time, Burst Time |
| **Priority Scheduling** | Non-Preemptive **and** Preemptive | Arrival Time, Burst Time, Priority |
| **Round Robin** | Preemptive | Arrival Time, Burst Time, Time Quantum |

> **Note:** FCFS is non-preemptive by nature, so it is implemented as non-preemptive.
> In Priority Scheduling, a **lower number means higher priority**.

### How each algorithm works

- **FCFS:** The process that arrives first runs first, until it finishes.
- **SJF (Non-Preemptive):** When the CPU becomes free, the arrived process with the smallest burst time runs to completion.
- **SJF (Preemptive / SRTF):** At every time unit, the process with the smallest *remaining* time runs. A newly arrived shorter job can interrupt the running one.
- **Priority (Non-Preemptive):** When the CPU becomes free, the arrived process with the highest priority runs to completion.
- **Priority (Preemptive):** A newly arrived process with higher priority interrupts the running one.
- **Round Robin:** Each process gets the CPU for at most one time quantum, then goes to the back of the ready queue.

Ties are broken by earlier arrival time, then by lower process number. If no process has arrived yet, the CPU is shown as **Idle**.

---

## ✨ Features

- 🎛️ **Control panel:** choose the algorithm, Preemptive / Non-Preemptive mode and time quantum
- 📝 **Process input:** set the number of processes and enter AT, BT and Priority for each one
- ✨ **Load Sample Data:** fills in test values with one click
- 📊 **Result cards:** Average Waiting Time, Average Turnaround Time, CPU Utilization and Throughput
- 📈 **Gantt chart:** colour-coded and interactive, with Idle time shown
- ⏱️ **Timeline replay:** drag a slider to watch the CPU step by step
- 📋 **Process table:** CT, TAT and WT for every process, downloadable as CSV
- ⚔️ **Compare algorithms:** runs every algorithm on the same input and shows the best one

---

## 📁 Project Structure

```
OS-CPU-Scheduling/
├── .streamlit/
│   └── config.toml          # Dark theme settings
├── algorithms/
│   ├── fcfs.py              # FCFS logic + console version
│   ├── sjf.py               # SJF / SRTF logic + console version
│   ├── priority.py          # Priority logic + console version
│   └── round_robin.py       # Round Robin logic + console version
├── app.py                   # Streamlit web dashboard
├── requirements.txt
└── README.md
```

Each file in `algorithms/` contains a function that the dashboard uses. Running the file directly starts its console version.

---

## 🚀 How to Run

### 1. Install the requirements

```bash
pip install -r requirements.txt
```

### 2. Run the web dashboard

```bash
streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`.

### 3. Run an algorithm in the console (optional)

```bash
cd algorithms
python fcfs.py
python sjf.py
python priority.py
python round_robin.py
```

---

## 🧮 Formulas

| Term | Formula |
|---|---|
| Completion Time (CT) | Time at which the process finishes |
| Turnaround Time (TAT) | TAT = CT − AT |
| Waiting Time (WT) | WT = TAT − BT |
| Average WT | Sum of WT ÷ Number of processes |
| Average TAT | Sum of TAT ÷ Number of processes |
| CPU Utilization | Busy time ÷ Total time × 100 |
| Throughput | Number of processes ÷ Total time |

---

## 🧪 Sample Test Cases

These are the values loaded by **Load Sample Data**, with the expected results.

**FCFS:** P1 (0, 5), P2 (1, 3), P3 (2, 8)

| Algorithm | Avg WT | Avg TAT |
|---|---|---|
| FCFS | 3.33 | 8.67 |

**SJF:** P1 (0, 8), P2 (1, 4), P3 (2, 9), P4 (3, 5)

| Algorithm | Avg WT | Avg TAT |
|---|---|---|
| SJF Non-Preemptive | 7.75 | 14.25 |
| SJF Preemptive (SRTF) | 6.5 | 13.0 |

**Priority:** P1 (0, 5, 3), P2 (1, 3, 1), P3 (2, 8, 4), P4 (3, 6, 2), written as (AT, BT, Priority)

| Algorithm | Avg WT | Avg TAT |
|---|---|---|
| Priority Non-Preemptive | 5.25 | 10.75 |
| Priority Preemptive | 5.5 | 11.0 |

**Round Robin (Quantum = 2):** P1 (0, 5), P2 (1, 3), P3 (2, 1), P4 (3, 2), P5 (4, 3)

| Algorithm | Avg WT | Avg TAT |
|---|---|---|
| Round Robin | 5.8 | 8.6 |

---

## 🛠️ Built With

- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/): web interface
- [Plotly](https://plotly.com/python/): Gantt chart and comparison chart
- [Pandas](https://pandas.pydata.org/): result tables

---

## 👤 Author

**Your Name**
Operating Systems: CPU Scheduling Assignment

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from algorithms.fcfs import fcfs
from algorithms.sjf import sjf
from algorithms.priority import priority
from algorithms.round_robin import round_robin

st.set_page_config(page_title="CPU Scheduling Simulator", page_icon="⚙️", layout="wide")

COLORS = ["#8b5cf6", "#06b6d4", "#f43f5e", "#f59e0b", "#10b981",
          "#3b82f6", "#ec4899", "#84cc16", "#f97316", "#14b8a6"]

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;800&display=swap');

html, body, [class*="css"], .stMarkdown, .stButton button {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: radial-gradient(circle at 10% 0%, #2a1b5c 0%, #0b1020 45%),
                radial-gradient(circle at 90% 100%, #0e3a4a 0%, #0b1020 50%);
    background-blend-mode: screen;
}

.hero {
    padding: 2.2rem 2rem;
    border-radius: 22px;
    background: linear-gradient(120deg, #7c3aed 0%, #2563eb 50%, #06b6d4 100%);
    box-shadow: 0 20px 60px rgba(124, 58, 237, 0.35);
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "";
    position: absolute;
    width: 320px;
    height: 320px;
    right: -80px;
    top: -120px;
    background: rgba(255, 255, 255, 0.12);
    border-radius: 50%;
}

.hero h1 {
    color: white;
    font-weight: 800;
    font-size: 2.6rem;
    margin: 0;
}

.hero p {
    color: rgba(255, 255, 255, 0.85);
    font-size: 1.05rem;
    margin: 0.4rem 0 0 0;
}

.badge {
    display: inline-block;
    padding: 0.25rem 0.8rem;
    margin-top: 0.9rem;
    margin-right: 0.4rem;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.18);
    color: white;
    font-size: 0.8rem;
    font-weight: 600;
}

.card {
    padding: 1.2rem 1.3rem;
    border-radius: 18px;
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(8px);
    transition: transform 0.2s ease, border 0.2s ease;
}

.card:hover {
    transform: translateY(-4px);
    border: 1px solid rgba(139, 92, 246, 0.6);
}

.card .label {
    color: #9aa3c7;
    font-size: 0.85rem;
    margin-bottom: 0.3rem;
}

.card .value {
    font-size: 2rem;
    font-weight: 800;
    background: linear-gradient(90deg, #a78bfa, #22d3ee);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.card .unit {
    color: #9aa3c7;
    font-size: 0.8rem;
}

.section {
    font-size: 1.3rem;
    font-weight: 700;
    margin: 1.6rem 0 0.6rem 0;
    padding-left: 0.7rem;
    border-left: 4px solid #8b5cf6;
}

.stButton button {
    width: 100%;
    border: none;
    border-radius: 14px;
    padding: 0.75rem 1rem;
    font-weight: 700;
    font-size: 1.05rem;
    color: white;
    background: linear-gradient(90deg, #7c3aed, #2563eb);
    box-shadow: 0 10px 30px rgba(124, 58, 237, 0.35);
}

.stButton button:hover {
    color: white;
    filter: brightness(1.15);
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #161c36 0%, #0b1020 100%);
    border-right: 1px solid rgba(255, 255, 255, 0.06);
}

.footer {
    text-align: center;
    color: #6b7399;
    font-size: 0.85rem;
    margin-top: 3rem;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>⚙️ CPU Scheduling Simulator</h1>
    <p>Visualize how the operating system decides which process gets the CPU</p>
    <span class="badge">FCFS</span>
    <span class="badge">SJF / SRTF</span>
    <span class="badge">Priority</span>
    <span class="badge">Round Robin</span>
</div>
""", unsafe_allow_html=True)
SAMPLES = {
    "FCFS": [[0, 5, 1], [1, 3, 1], [2, 8, 1]],
    "SJF": [[0, 8, 1], [1, 4, 1], [2, 9, 1], [3, 5, 1]],
    "Priority": [[0, 5, 3], [1, 3, 1], [2, 8, 4], [3, 6, 2]],
    "Round Robin": [[0, 5, 1], [1, 3, 1], [2, 1, 1], [3, 2, 1], [4, 3, 1]],
}


def make_table(rows):
    return pd.DataFrame({
        "Process": ["P" + str(i + 1) for i in range(len(rows))],
        "Arrival Time": [r[0] for r in rows],
        "Burst Time": [r[1] for r in rows],
        "Priority": [r[2] for r in rows],
    })


if "data" not in st.session_state:
    st.session_state.data = make_table(SAMPLES["FCFS"])
    st.session_state.version = 0
    st.session_state.n = 3


def load_sample():
    rows = SAMPLES[st.session_state.algo]
    st.session_state.data = make_table(rows)
    st.session_state.n = len(rows)
    st.session_state.version += 1
    st.session_state.pop("result", None)


with st.sidebar:
    st.markdown("## 🎛️ Control Panel")

    algo = st.selectbox("Choose Algorithm", ["FCFS", "SJF", "Priority", "Round Robin"], key="algo")

    preemptive = False
    tq = 2

    if algo == "FCFS":
        st.info("FCFS is non-preemptive by nature.")
    elif algo == "Round Robin":
        st.info("Round Robin is always preemptive.")
        tq = st.number_input("Time Quantum", min_value=1, value=2, step=1)
    else:
        mode = st.radio("Scheduling Type", ["Non-Preemptive", "Preemptive"], horizontal=True)
        preemptive = mode == "Preemptive"
        if algo == "Priority":
            st.caption("Lower number = higher priority")

    st.divider()
    n = st.number_input("Number of Processes", min_value=1, max_value=15, step=1, key="n")
    st.button("✨ Load Sample Data", on_click=load_sample)

    st.divider()
    st.markdown("**Legend**")
    st.caption("AT = Arrival Time · BT = Burst Time")
    st.caption("CT = Completion Time · TAT = Turnaround Time")
    st.caption("WT = Waiting Time")

    old = st.session_state.data
if n != len(old):
    rows = []
    for i in range(n):
        if i < len(old):
            rows.append([int(old.iloc[i]["Arrival Time"]), int(old.iloc[i]["Burst Time"]), int(old.iloc[i]["Priority"])])
        else:
            rows.append([0, 1, 1])
    st.session_state.data = make_table(rows)
    st.session_state.version += 1
    st.session_state.pop("result", None)

st.markdown('<div class="section">📝 Process Details</div>', unsafe_allow_html=True)

columns = ["Process", "Arrival Time", "Burst Time"]
if algo == "Priority":
    columns.append("Priority")

edited = st.data_editor(
    st.session_state.data,
    key="editor_" + str(st.session_state.version),
    hide_index=True,
    width="stretch",
    num_rows="fixed",
    disabled=["Process"],
    column_order=columns,
    column_config={
        "Arrival Time": st.column_config.NumberColumn(min_value=0, step=1, required=True),
        "Burst Time": st.column_config.NumberColumn(min_value=1, step=1, required=True),
        "Priority": st.column_config.NumberColumn(min_value=0, step=1, required=True),
    },
)
st.session_state.data = edited

def run_algorithm(name, at, bt, pr, is_pre, quantum):
    if name == "FCFS":
        return fcfs(at, bt)
    if name == "SJF":
        return sjf(at, bt, is_pre)
    if name == "Priority":
        return priority(at, bt, pr, is_pre)
    return round_robin(at, bt, quantum)


if st.button("🚀 Run Simulation"):
    at = [int(x) for x in edited["Arrival Time"]]
    bt = [int(x) for x in edited["Burst Time"]]
    pr = [int(x) for x in edited["Priority"]]

    if min(bt) <= 0 or min(at) < 0:
        st.error("Arrival time cannot be negative and burst time must be at least 1.")
    else:
        gantt, ct, tat, wt = run_algorithm(algo, at, bt, pr, preemptive, tq)
        st.session_state.result = {
            "algo": algo, "preemptive": preemptive, "tq": tq,
            "at": at, "bt": bt, "pr": pr,
            "gantt": [list(g) for g in gantt], "ct": ct, "tat": tat, "wt": wt,
        }

def color_of(name):
    if name == "Idle":
        return "#3a4062"
    return COLORS[(int(name[1:]) - 1) % len(COLORS)]


def draw_gantt(gantt, upto=None):
    fig = go.Figure()
    ticks = []
    for name, start, end in gantt:
        if upto is not None:
            if start >= upto:
                continue
            end = min(end, upto)
        fig.add_trace(go.Bar(
            x=[end - start], y=["CPU"], base=[start], orientation="h",
            marker=dict(color=color_of(name), line=dict(color="#0b1020", width=2)),
            text=name, textposition="inside", insidetextanchor="middle",
            textfont=dict(color="white", size=15, family="Poppins"),
            hovertemplate=name + "<br>Start: " + str(start) + "<br>End: " + str(end) + "<extra></extra>",
            showlegend=False,
        ))
        ticks.append(start)
        ticks.append(end)

    full_end = gantt[-1][2]
    fig.update_layout(
        barmode="overlay", height=190,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(tickmode="array", tickvals=sorted(set(ticks)), range=[gantt[0][1], full_end],
                   color="#c7cdea", gridcolor="rgba(255,255,255,0.08)", title="Time"),
        yaxis=dict(visible=False),
        font=dict(family="Poppins"),
    )
    return fig


def card(col, label, value, unit):
    col.markdown(
        '<div class="card"><div class="label">' + label + '</div>'
        '<div class="value">' + value + '</div>'
        '<div class="unit">' + unit + '</div></div>',
        unsafe_allow_html=True,
    )


if "result" in st.session_state:
    r = st.session_state.result
    n_done = len(r["at"])
    gantt = r["gantt"]

    title = r["algo"]
    if r["algo"] in ["SJF", "Priority"]:
        title = title + (" (Preemptive)" if r["preemptive"] else " (Non-Preemptive)")
    if r["algo"] == "Round Robin":
        title = title + " (Quantum = " + str(r["tq"]) + ")"

    avg_wt = sum(r["wt"]) / n_done
    avg_tat = sum(r["tat"]) / n_done
    total_time = gantt[-1][2] - gantt[0][1]
    busy = sum(g[2] - g[1] for g in gantt if g[0] != "Idle")
    utilization = busy / total_time * 100
    throughput = n_done / total_time

    st.markdown('<div class="section">📊 Results · ' + title + '</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    card(c1, "Average Waiting Time", str(round(avg_wt, 2)), "time units")
    card(c2, "Average Turnaround Time", str(round(avg_tat, 2)), "time units")
    card(c3, "CPU Utilization", str(round(utilization, 1)) + "%", "busy time / total time")
    card(c4, "Throughput", str(round(throughput, 3)), "processes per time unit")

    tab1, tab2, tab3 = st.tabs(["📈 Gantt Chart", "📋 Process Table", "⚔️ Compare Algorithms"])

    with tab1:
        moment = st.slider("⏱️ Replay the timeline: drag left to watch the CPU step by step",
                           min_value=gantt[0][1], max_value=gantt[-1][2], value=gantt[-1][2])
        st.plotly_chart(draw_gantt(gantt, moment), width="stretch", key="gantt_chart")
        running = "Idle"
        for name, start, end in gantt:
            if start <= moment < end:
                running = name
        finished = [("P" + str(i + 1)) for i in range(n_done) if r["ct"][i] <= moment]
        a, b = st.columns(2)
        a.success("Running at time " + str(moment) + ":  **" + (running if moment < gantt[-1][2] else "Done") + "**")
        b.info("Finished: " + (", ".join(finished) if finished else "none yet"))

    with tab2:
        table = pd.DataFrame({
            "Process": ["P" + str(i + 1) for i in range(n_done)],
            "AT": r["at"],
            "BT": r["bt"],
        })
        if r["algo"] == "Priority":
            table["Priority"] = r["pr"]
        table["CT"] = r["ct"]
        table["TAT"] = r["tat"]
        table["WT"] = r["wt"]

        st.dataframe(table, hide_index=True, width="stretch")
        st.caption("TAT = CT − AT        WT = TAT − BT")
        st.download_button("⬇️ Download Result (CSV)", table.to_csv(index=False),
                           file_name="scheduling_result.csv", mime="text/csv")

    with tab3:
        st.write("Same processes, every algorithm. Lower is better.")
        rows = []
        tests = [
            ("FCFS", "FCFS", False),
            ("SJF (Non-Pre)", "SJF", False),
            ("SJF (Pre / SRTF)", "SJF", True),
            ("Priority (Non-Pre)", "Priority", False),
            ("Priority (Pre)", "Priority", True),
            ("Round Robin (Q=" + str(r["tq"]) + ")", "Round Robin", True),
        ]
        for label, name, is_pre in tests:
            g, c, t, w = run_algorithm(name, r["at"], r["bt"], r["pr"], is_pre, r["tq"])
            rows.append([label, round(sum(w) / n_done, 2), round(sum(t) / n_done, 2)])

        compare = pd.DataFrame(rows, columns=["Algorithm", "Avg WT", "Avg TAT"])

        fig = go.Figure()
        fig.add_trace(go.Bar(x=compare["Algorithm"], y=compare["Avg WT"], name="Avg Waiting Time",
                             marker_color="#8b5cf6", text=compare["Avg WT"], textposition="outside"))
        fig.add_trace(go.Bar(x=compare["Algorithm"], y=compare["Avg TAT"], name="Avg Turnaround Time",
                             marker_color="#06b6d4", text=compare["Avg TAT"], textposition="outside"))
        fig.update_layout(
            barmode="group", height=420,
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Poppins", color="#c7cdea"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
            legend=dict(orientation="h", y=1.12),
            margin=dict(t=40),
        )
        st.plotly_chart(fig, width="stretch", key="compare_chart")

        best = compare.loc[compare["Avg WT"].idxmin(), "Algorithm"]
        st.success("🏆 Lowest average waiting time for this input: **" + best + "**")
        st.dataframe(compare, hide_index=True, width="stretch")
        if r["algo"] != "Priority":
            st.caption("Priority results use the Priority column values (switch to Priority to edit them).")

else:
    st.info("👈 Pick an algorithm, fill in the processes (or load sample data), then press **Run Simulation**.")

st.markdown('<div class="footer">Operating Systems · CPU Scheduling Assignment</div>', unsafe_allow_html=True)
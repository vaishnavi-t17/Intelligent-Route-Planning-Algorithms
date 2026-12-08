
"""Interactive route planning and algorithm comparison dashboard."""

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

from algorithms import generate_environment, run_search


st.set_page_config(
    page_title="Intelligent Route Planner",
    page_icon="🧭",
    layout="wide"
)


def plot_navigation(grid, start, goal, result):
    """Visualise the environment and calculated route."""
    fig, ax = plt.subplots(figsize=(8, 7))

    terrain_colors = ListedColormap([
        "#263238",
        "#E8F5E9",
        "#E8F5E9",
        "#FFCC80"
    ])

    ax.imshow(grid, cmap=terrain_colors, vmin=0, vmax=3)

    if result["path"]:
        rows, cols = zip(*result["path"])

        ax.plot(
            cols, rows,
            color="#1565C0",
            linewidth=2.5,
            marker="o",
            markersize=3,
            zorder=3
        )

    ax.scatter(
        start[1], start[0],
        color="#2E7D32",
        marker="s",
        s=150,
        zorder=4
    )

    ax.scatter(
        goal[1], goal[0],
        color="#D32F2F",
        marker="*",
        s=220,
        zorder=5
    )

    ax.set_title(
        f"{result['algorithm']} - Navigation Route",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Column")
    ax.set_ylabel("Row")

    legend = [
        Patch(facecolor="#263238", label="Obstacle"),
        Patch(facecolor="#E8F5E9", label="Normal Terrain"),
        Patch(facecolor="#FFCC80", label="High-Cost Terrain"),
        Patch(facecolor="#1565C0", label="Route"),
        Patch(facecolor="#2E7D32", label="Start"),
        Patch(facecolor="#D32F2F", label="Destination")
    ]

    ax.legend(
        handles=legend,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.10),
        ncol=3,
        frameon=False
    )

    fig.tight_layout()

    return fig


st.title("Intelligent Route Planning Simulator")

st.markdown(
    "An interactive navigation system for weighted environments "
    "using BFS, Dijkstra's algorithm and A* search."
)

st.divider()

# Navigation configuration

st.sidebar.header("Navigation Configuration")

size = st.sidebar.slider(
    "Grid Dimension",
    min_value=5,
    max_value=100,
    value=20,
    step=5
)

density = st.sidebar.slider(
    "Obstacle Density (%)",
    min_value=0,
    max_value=45,
    value=20,
    step=5
)

seed = st.sidebar.number_input(
    "Random Seed",
    min_value=0,
    max_value=100000,
    value=42,
    step=1
)

algorithm = st.sidebar.selectbox(
    "Search Algorithm",
    ["BFS", "Dijkstra", "A*"],
    index=2
)

st.sidebar.divider()

st.sidebar.subheader("Starting Position")

start_row = st.sidebar.number_input(
    "Start Row", 0, size - 1, 0
)

start_col = st.sidebar.number_input(
    "Start Column", 0, size - 1, 0
)

st.sidebar.subheader("Destination")

goal_row = st.sidebar.number_input(
    "Destination Row", 0, size - 1, size - 1
)

goal_col = st.sidebar.number_input(
    "Destination Column", 0, size - 1, size - 1
)

start = (int(start_row), int(start_col))
goal = (int(goal_row), int(goal_col))

st.sidebar.divider()

compare_all = st.sidebar.checkbox(
    "Compare All Algorithms",
    value=True
)

calculate = st.sidebar.button(
    "Calculate Route",
    type="primary",
    use_container_width=True
)

# Environment generation and route calculation

if calculate or "navigation" not in st.session_state:

    grid = generate_environment(
        size,
        density / 100,
        int(seed)
    )

    grid[start] = 1
    grid[goal] = 1

    result = run_search(grid, start, goal, algorithm)

    comparison = []

    if compare_all:
        for name in ["BFS", "Dijkstra", "A*"]:

            search_result = run_search(
                grid, start, goal, name
            )

            comparison.append({
                "Algorithm": name,
                "Path Found": search_result["path_found"],
                "Path Length": search_result["path_length"],
                "Path Cost": search_result["path_cost"],
                "Explored Nodes": search_result["explored_nodes"],
                "Execution Time (ms)": round(
                    search_result["execution_time"], 4
                )
            })

    st.session_state.navigation = {
        "grid": grid,
        "start": start,
        "goal": goal,
        "result": result,
        "comparison": comparison
    }


navigation = st.session_state.navigation

grid = navigation["grid"]
start = navigation["start"]
goal = navigation["goal"]
result = navigation["result"]

st.caption(
    "Displayed results correspond to the most recently "
    "calculated environment. Apply new settings using "
    "Calculate Route."
)

# Performance dashboard

st.subheader("Navigation Performance")

if result["path_found"]:
    st.success("Route successfully calculated.")
else:
    st.warning("No accessible route exists in this environment.")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Path Length",
    result["path_length"] if result["path_found"] else "N/A"
)

col2.metric(
    "Movement Cost",
    result["path_cost"] if result["path_found"] else "N/A"
)

col3.metric(
    "Explored Nodes",
    result["explored_nodes"]
)

col4.metric(
    "Execution Time",
    f"{result['execution_time']:.3f} ms"
)

st.divider()

# Navigation visualisation

left, right = st.columns([2, 1])

with left:
    st.subheader("Navigation Map")

    fig = plot_navigation(grid, start, goal, result)

    st.pyplot(fig)
    plt.close(fig)

with right:
    st.subheader("Environment Summary")

    st.write("**Selected Algorithm:**", result["algorithm"])
    st.write("**Grid Dimensions:**", grid.shape)
    st.write("**Total Cells:**", grid.size)
    st.write("**Obstacles:**", int((grid == 0).sum()))
    st.write("**Normal Terrain:**", int((grid == 1).sum()))
    st.write("**High-Cost Terrain:**", int((grid == 3).sum()))
    st.write("**Starting Position:**", start)
    st.write("**Destination:**", goal)

    st.info(
        "BFS minimises movement count. Dijkstra and A* "
        "minimise accumulated terrain cost."
    )

# Algorithm comparison dashboard

if navigation["comparison"]:

    st.divider()

    st.subheader("Comparative Algorithm Analysis")

    comparison_df = pd.DataFrame(
        navigation["comparison"]
    )

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )

    chart1, chart2 = st.columns(2)

    with chart1:
        st.markdown("**Explored Nodes Comparison**")

        st.bar_chart(
            comparison_df.set_index("Algorithm")[
                "Explored Nodes"
            ]
        )

    with chart2:
        st.markdown("**Execution Time Comparison**")

        st.bar_chart(
            comparison_df.set_index("Algorithm")[
                "Execution Time (ms)"
            ]
        )

    st.download_button(
        "Download Comparison Results",
        comparison_df.to_csv(index=False),
        file_name="algorithm_comparison.csv",
        mime="text/csv"
    )

# Route details

with st.expander("View Calculated Route Coordinates"):

    if result["path"]:
        route_df = pd.DataFrame(
            result["path"],
            columns=["Row", "Column"]
        )

        st.dataframe(route_df, use_container_width=True)

        st.download_button(
            "Download Route Coordinates",
            route_df.to_csv(index=False),
            file_name="navigation_route.csv",
            mime="text/csv"
        )
    else:
        st.write("No route coordinates are available.")

st.divider()

st.caption(
    "Intelligent Route Planning | "
    "Graph Search and Computational Performance Analysis"
)

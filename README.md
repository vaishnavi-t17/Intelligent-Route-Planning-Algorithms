# Intelligent Route Planning Using Graph Search Algorithms

## Overview

This project explores how different search algorithms solve route planning problems in environments containing obstacles and varying movement costs. It compares Breadth-First Search (BFS), Dijkstra's algorithm and A* search to understand their effectiveness in finding efficient navigation routes.

The project combines Python-based algorithm implementation, experimental analysis and an interactive Streamlit application.

## Key Features

- Implementation of BFS, Dijkstra's algorithm and A* search.
- Randomly generated environments with configurable obstacles and terrain costs.
- Performance comparison across different grid sizes.
- Interactive route visualisation and navigation controls.
- Export of calculated routes and comparison results in CSV format.

## Experimental Results

The algorithms were evaluated across 75 randomly generated environments. The following results represent one demonstration using a 20 × 20 grid.

| Metric | BFS | Dijkstra | A* |
|---|---:|---:|---:|
| Path Length | 38 | 40 | 40 |
| Movement Cost | 64 | 48 | 48 |
| Explored Nodes | 305 | 304 | 222 |

The results illustrate that the shortest route is not always the most cost-efficient. In this example, A* achieved the same movement cost as Dijkstra while exploring fewer nodes.

## Application Preview

![Application Dashboard](screenshots/01_application_dashboard.png)

![Navigation Map](screenshots/02_navigation_map.png)

![Algorithm Comparison](screenshots/03_algorithm_comparison.png)

## Technologies Used

Python, NumPy, Pandas, Matplotlib, Streamlit and Jupyter Notebook.

## Running the Application

Download or clone this repository and open a terminal inside the project folder.

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

The Jupyter Notebook can also be viewed directly on GitHub, including its saved experimental results and visualisations.

## Live Demo

[Launch the Interactive Route Planning Simulator](https://intelligent-route-planning.streamlit.app)

Explore different search algorithms, customise navigation environments and compare their performance directly in your browser. No installation is required.

## Author

Vaishnavi Thyagaraju

# Observability Practices Demo 🚀

This repository accompanies my article on **"Observability Practices in Modern Microservices"**. It demonstrates a "Glass Box" approach using Python, FastAPI, and OpenTelemetry.

## What is this?
A simple API that generates the three pillars of observability data simultaneously:
1.  **Logs**: Context-rich event recording.
2.  **Metrics**: Aggregated counters (Dice rolls).
3.  **Traces**: Waterfall visualization of the request latency.

## 🛠️ Tech Stack
* **Python 3.9+**
* **FastAPI** (Web Framework)
* **OpenTelemetry** (Standard for generating telemetry)

## ⚡ How to Run
1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the server:**
    ```bash
    python main.py
    ```

3.  **Generate Data:**
    Open your browser and visit: `http://localhost:8000/roll?player=Mario&sides=20`

4.  **Observe:**
    Check your terminal. You will see the JSON Logs, the Metric Counter increasing, and the Trace Spans detailing the execution time.
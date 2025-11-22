import logging
import random
from typing import Optional
from fastapi import FastAPI, HTTPException
# OpenTelemetry Imports
from opentelemetry import trace, metrics
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import ConsoleSpanExporter, SimpleSpanProcessor
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader, ConsoleMetricExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

# ==========================================
# 1. OBSERVABILITY SETUP (The "Plumbing")
# ==========================================

# A. TRACING SETUP
# We set up a tracer to track requests as they move through the code.
trace.set_tracer_provider(TracerProvider())
tracer = trace.get_tracer_provider().get_tracer(__name__)
# In production, replace ConsoleSpanExporter with OTLPSpanExporter (for Azure/Datadog)
trace.get_tracer_provider().add_span_processor(
    SimpleSpanProcessor(ConsoleSpanExporter())
)

# B. METRICS SETUP
# We set up a meter to count events (like 1, 2, 3...).
metric_reader = PeriodicExportingMetricReader(ConsoleMetricExporter())
provider = MeterProvider(metric_readers=[metric_reader])
metrics.set_meter_provider(provider)
meter = metrics.get_meter_provider().get_meter(__name__)

# Custom Metric: Counter for how many times the dice is rolled
roll_counter = meter.create_counter(
    "game.dice_rolls",
    description="Counts the number of times the dice has been rolled"
)

# C. LOGGING SETUP
# We use standard logging, but in a real app, this should be structured JSON.
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ObservabilityDemo")

# ==========================================
# 2. APP LOGIC
# ==========================================

app = FastAPI(title="Observability Best Practices Demo")

# Auto-instrumentation: This automatically captures HTTP method, route, and status codes.
FastAPIInstrumentor.instrument_app(app)

@app.get("/roll")
async def roll_dice(sides: int = 6, player: str = "Anonymous"):
    
    # MANUAL TRACING: We create a custom "span" to measure this specific block of code
    with tracer.start_as_current_span("process_roll_logic") as span:
        
        # ATTRIBUTES: adding context to the trace (The "Glass Box" effect)
        span.set_attribute("user.player_name", player)
        span.set_attribute("game.sides", sides)

        logger.info(f"Received request from {player} to roll a {sides}-sided dice.")

        if sides < 1:
            # Log the error and the trace will capture the exception automatically
            logger.error("Invalid dice side count requested.")
            raise HTTPException(status_code=400, detail="Sides must be >= 1")

        result = random.randint(1, sides)
        
        # METRIC UPDATE: Increment the counter
        roll_counter.add(1, {"player_type": "registered" if player != "Anonymous" else "guest"})
        
        logger.info(f"Result generated: {result}")
        
        return {
            "player": player,
            "roll": result,
            "message": "Check your terminal to see the Log, Metric, and Trace generated!"
        }

if __name__ == "__main__":
    import uvicorn
    print("Starting Observability Demo...")
    uvicorn.run(app, host="0.0.0.0", port=8000)
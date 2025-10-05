# # from fastapi import FastAPI, Request
# # from fastapi.middleware.cors import CORSMiddleware
# # import json, math, os
# # from typing import List, Dict, Any

# # app = FastAPI()

# # # Enable CORS for POST from any origin
# # app.add_middleware(
# #     CORSMiddleware,
# #     allow_origins=["*"],
# #     allow_methods=["POST"],
# #     allow_headers=["*"]
# # )

# # # Load telemetry file
# # DATA_PATH = os.path.join(os.path.dirname(__file__), "telemetry.json")
# # with open(DATA_PATH, "r", encoding="utf-8") as f:
# #     TELEMETRY = json.load(f)

# # def mean(values: List[float]) -> float:
# #     return sum(values) / len(values) if values else 0.0

# # def percentile(values: List[float], p: float) -> float:
# #     """Compute p-th percentile without numpy"""
# #     if not values:
# #         return 0.0
# #     vals = sorted(values)
# #     k = (len(vals) - 1) * p / 100
# #     f, c = math.floor(k), math.ceil(k)
# #     if f == c:
# #         return vals[int(k)]
# #     return vals[int(f)] + (vals[int(c)] - vals[int(f)]) * (k - f)

# # @app.post("/")
# # async def region_metrics(request: Request) -> Dict[str, Any]:
# #     """
# #     Input:
# #       {"regions": ["apac","emea"], "threshold_ms": 168}
# #     Output:
# #       {"apac": {...}, "emea": {...}}
# #     """
# #     body = await request.json()
# #     regions = body.get("regions", [])
# #     threshold = body.get("threshold_ms", 180)

# #     result = {}
# #     for region in regions:
# #         recs = [r for r in TELEMETRY if r["region"] == region]
# #         latencies = [r["latency_ms"] for r in recs]
# #         uptimes = [r["uptime_pct"] for r in recs]

# #         result[region] = {
# #             "avg_latency": round(mean(latencies), 2),
# #             "p95_latency": round(percentile(latencies, 95), 2),
# #             "avg_uptime": round(mean(uptimes), 3),
# #             "breaches": sum(1 for l in latencies if l > threshold)
# #         }

# #     return result

# from fastapi import FastAPI, Request
# from fastapi.middleware.cors import CORSMiddleware
# import json, numpy as np

# app = FastAPI()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_methods=["POST"],
#     allow_headers=["*"],
# )

# @app.post("/")
# async def telemetry(request: Request):
#     data = await request.json()
#     regions = data.get("regions", [])
#     threshold = data.get("threshold_ms", 180)

#     # Example simulated data (since local files aren't accessible on Vercel)
#     result = {}
#     for region in regions:
#         latencies = np.random.normal(160, 20, 100)
#         uptimes = np.random.uniform(97, 99, 100)
#         breaches = int((latencies > threshold).sum())
#         result[region] = {
#             "avg_latency": round(float(np.mean(latencies)), 2),
#             "p95_latency": round(float(np.percentile(latencies, 95)), 2),
#             "avg_uptime": round(float(np.mean(uptimes)), 3),
#             "breaches": breaches
#         }

#     return result
# import os, json

# BASE_DIR = os.path.dirname(__file__)
# with open(os.path.join(BASE_DIR, "../telemetry.json"), "r") as f:
#     TELEMETRY = json.load(f)


from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import numpy as np

app = FastAPI()

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)

# Embedded telemetry data (from your JSON)
TELEMETRY = [
    {"region": "apac", "service": "catalog", "latency_ms": 152.84, "uptime_pct": 99.354},
    {"region": "apac", "service": "checkout", "latency_ms": 177.01, "uptime_pct": 98.408},
    {"region": "apac", "service": "analytics", "latency_ms": 204.5, "uptime_pct": 97.257},
    {"region": "apac", "service": "catalog", "latency_ms": 169.43, "uptime_pct": 97.314},
    {"region": "apac", "service": "catalog", "latency_ms": 151.43, "uptime_pct": 98.581},
    {"region": "apac", "service": "checkout", "latency_ms": 116.62, "uptime_pct": 98.776},
    {"region": "apac", "service": "catalog", "latency_ms": 115.21, "uptime_pct": 97.683},
    {"region": "apac", "service": "analytics", "latency_ms": 151.18, "uptime_pct": 97.604},
    {"region": "apac", "service": "payments", "latency_ms": 190.77, "uptime_pct": 97.154},
    {"region": "apac", "service": "checkout", "latency_ms": 150.17, "uptime_pct": 99.269},
    {"region": "apac", "service": "support", "latency_ms": 156.62, "uptime_pct": 99.407},
    {"region": "apac", "service": "support", "latency_ms": 193.05, "uptime_pct": 97.534},
    {"region": "emea", "service": "analytics", "latency_ms": 179.54, "uptime_pct": 97.432},
    {"region": "emea", "service": "support", "latency_ms": 228.07, "uptime_pct": 98.594},
    {"region": "emea", "service": "analytics", "latency_ms": 180.93, "uptime_pct": 97.979},
    {"region": "emea", "service": "payments", "latency_ms": 132.78, "uptime_pct": 99.197},
    {"region": "emea", "service": "recommendations", "latency_ms": 188.72, "uptime_pct": 98.587},
    {"region": "emea", "service": "checkout", "latency_ms": 168.09, "uptime_pct": 97.979},
    {"region": "emea", "service": "catalog", "latency_ms": 106.57, "uptime_pct": 98.445},
    {"region": "emea", "service": "payments", "latency_ms": 122.74, "uptime_pct": 97.36},
    {"region": "emea", "service": "support", "latency_ms": 126.98, "uptime_pct": 98.214},
    {"region": "emea", "service": "support", "latency_ms": 156.65, "uptime_pct": 98.655},
    {"region": "emea", "service": "support", "latency_ms": 183.36, "uptime_pct": 98.83},
    {"region": "emea", "service": "catalog", "latency_ms": 117.53, "uptime_pct": 97.831},
    {"region": "amer", "service": "checkout", "latency_ms": 151.22, "uptime_pct": 99.216},
    {"region": "amer", "service": "recommendations", "latency_ms": 171.27, "uptime_pct": 98.963},
    {"region": "amer", "service": "analytics", "latency_ms": 134.91, "uptime_pct": 98.99},
    {"region": "amer", "service": "catalog", "latency_ms": 131.14, "uptime_pct": 97.141},
    {"region": "amer", "service": "checkout", "latency_ms": 185.09, "uptime_pct": 97.581},
    {"region": "amer", "service": "support", "latency_ms": 218.71, "uptime_pct": 97.447},
    {"region": "amer", "service": "support", "latency_ms": 163.93, "uptime_pct": 97.303},
    {"region": "amer", "service": "checkout", "latency_ms": 169.12, "uptime_pct": 98.329},
    {"region": "amer", "service": "analytics", "latency_ms": 181.37, "uptime_pct": 98.12},
    {"region": "amer", "service": "payments", "latency_ms": 171.25, "uptime_pct": 98.445},
    {"region": "amer", "service": "analytics", "latency_ms": 167.48, "uptime_pct": 98.582},
    {"region": "amer", "service": "catalog", "latency_ms": 164.92, "uptime_pct": 99.035}
]

@app.post("/")
async def telemetry(request: Request):
    payload = await request.json()
    regions = payload.get("regions", [])
    threshold = payload.get("threshold_ms", 180)

    result = {}
    for region in regions:
        region_data = [r for r in TELEMETRY if r["region"] == region]
        latencies = np.array([r["latency_ms"] for r in region_data])
        uptimes = np.array([r["uptime_pct"] for r in region_data])
        breaches = int((latencies > threshold).sum())

        result[region] = {
            "avg_latency": round(float(latencies.mean()), 2) if len(latencies) > 0 else 0,
            "p95_latency": round(float(np.percentile(latencies, 95)), 2) if len(latencies) > 0 else 0,
            "avg_uptime": round(float(uptimes.mean()), 3) if len(uptimes) > 0 else 0,
            "breaches": breaches
        }

    return result

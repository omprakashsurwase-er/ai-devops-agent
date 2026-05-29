from fastapi import FastAPI
from mcp_server.tools import get_failed_pods, get_cluster_health

app = FastAPI(title="MCP DevOps Agent")

@app.get("/")
def home():
    return {"message": "MCP Server Running"}

@app.get("/tools/failed-pods")
def failed_pods():
    return get_failed_pods()

@app.get("/tools/cluster-health")
def cluster_health():
    return get_cluster_health()

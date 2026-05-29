import boto3
import json
import requests

# ---------------------------
# BEDROCK CLIENT
# ---------------------------
bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="ap-south-1"
)

MCP_URL = "http://localhost:8000"  # later EKS service URL


# ---------------------------
# CALL MCP TOOL
# ---------------------------
def call_mcp(tool):
    if tool == "failed_pods":
        return requests.get(f"{MCP_URL}/tools/failed-pods").json()

    if tool == "cluster_health":
        return requests.get(f"{MCP_URL}/tools/cluster-health").json()

    return {"error": "unknown tool"}


# ---------------------------
# AI ORCHESTRATOR
# ---------------------------
def ask_agent(user_input):

    prompt = f"""
You are a DevOps AI Agent.

You can use tools:
1. failed_pods
2. cluster_health

User query: {user_input}

Return ONLY JSON:
{{
  "tool": "failed_pods or cluster_health or none",
  "answer": "final response"
}}
"""

    response = bedrock.invoke_model(
        modelId="anthropic.claude-3-sonnet-20240229-v1:0",
        body=json.dumps({
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 500,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        })
    )

    result = json.loads(response["body"].read())
    text = result["content"][0]["text"]

    try:
        data = json.loads(text)
    except:
        return {"error": "invalid model response", "raw": text}

    tool = data.get("tool")

    if tool in ["failed_pods", "cluster_health"]:
        tool_result = call_mcp(tool)
        return {
            "ai_response": data.get("answer"),
            "tool_result": tool_result
        }

    return {"ai_response": data.get("answer")}

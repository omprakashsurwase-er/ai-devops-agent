from config import MODE

def get_failed_pods():
    if MODE == "local":
        return [
            {"pod": "api-1", "status": "CrashLoopBackOff"},
            {"pod": "worker-2", "status": "Error"}
        ]
    return {"message": "connect to EKS here"}

def get_cluster_health():
    return {"status": "healthy", "mode": MODE}

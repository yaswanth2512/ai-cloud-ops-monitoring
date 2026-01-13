import psutil
import time
import json

def collect_metrics():
    return {
        "cpu_percent": psutil.cpu_percent(),
        "memory_percent": psutil.virtual_memory().percent,
        "disk_percent": psutil.disk_usage('/').percent
    }

if __name__ == "__main__":
    while True:
        metrics = collect_metrics()
        print(json.dumps(metrics))
        time.sleep(5)


import os
import subprocess

def cloud_info():
    return {
        "name": "NYKZ CLOUD",
        "engine": "Remote PC",
        "status": "waiting",
        "gpu": "Not connected",
        "storage": "Persistent storage required"
    }

def check_gpu():
    try:
        result = subprocess.run(
            ["nvidia-smi"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            return result.stdout
    except Exception:
        pass

    return "GPU NVIDIA não conectada"

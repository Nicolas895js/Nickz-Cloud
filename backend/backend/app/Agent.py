
import platform
import os
import shutil
import subprocess


def get_gpu():
    try:
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=name",
             "--format=csv,noheader"],
            capture_output=True,
            text=True,
            timeout=5
        )

        if result.returncode == 0:
            return result.stdout.strip()

    except Exception:
        pass

    return "GPU não detectada"


def get_storage():
    total, used, free = shutil.disk_usage("/")

    return {
        "total_gb": round(total / (1024**3), 2),
        "used_gb": round(used / (1024**3), 2),
        "free_gb": round(free / (1024**3), 2)
    }


def get_agent_info():
    return {
        "name": "NYKZ CLOUD AGENT",
        "status": "online",
        "system": platform.system(),
        "processor": platform.processor(),
        "gpu": get_gpu(),
        "storage": get_storage()
    }


import os
import json
import time
import platform
import shutil
import subprocess
import urllib.request
import urllib.error

API_URL = os.getenv(
    "NYKZ_API_URL",
    "https://nickz-cloud.onrender.com"
)

TOKEN = os.getenv("NYKZ_TOKEN")


def detect_gpu():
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


def collect_info():
    disk = shutil.disk_usage("/")

    return {
        "name": platform.node(),
        "status": "online",
        "system": platform.system(),
        "processor": platform.processor(),
        "gpu": detect_gpu(),
        "storage": {
            "total_gb": round(disk.total / 1024**3, 2),
            "free_gb": round(disk.free / 1024**3, 2)
        }
    }


def connect():
    if not TOKEN:
        print("ERRO: configure o token NYKZ_TOKEN")
        return

    data = json.dumps(collect_info()).encode("utf-8")

    request = urllib.request.Request(
        API_URL + "/agent/register",
        data=data,
        headers={
            "Content-Type": "application/json",
            "X-NYKZ-TOKEN": TOKEN
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(
            request, timeout=20
        ) as response:
            print("Resposta:", response.read().decode())

    except Exception as error:
        print("Falha na conexão:", error)


if __name__ == "__main__":
    while True:
        connect()
        time.sleep(30)

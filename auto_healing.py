import subprocess

def restart_service(service_name):
    try:
        subprocess.run(["sudo","systemctl","restart",service_name], check=True)
        print(f"{service_name} restarted successfully")
    except subprocess.CalledProcessError:
        print(f"Failed to restart {service_name}")

if __name__ == "__main__":
    restart_service("nginx")

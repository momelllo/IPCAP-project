#Project main
import json
import sys
import os
import subprocess
from typing import List
from pydantic import ValidationError

from src.machine import Machine
from src.logger import logger

#Function to get user input for machine configurations
def get_user_input() -> List[Machine]:
    machines: List[Machine] = []
    seen_names = set()

    while True:
        name = input("Enter machine name (or 'done' to finish): ").strip()
        if name.lower() == "done":
            break
        if not name:
            logger.error("Empty name provided.")
            continue
        if name in seen_names:
            logger.error(f"Duplicate machine name: {name}")
            continue

        os_choice = input("Enter OS (Ubuntu/CentOS): ").strip()

        try:
            cpu = float(input("Enter vCPU count (e.g., 2, 4): ").strip())
            memory = float(input("Enter memory in GB (e.g., 4, 8): ").strip())
            storage = float(input("Enter storage in GB (e.g., 30, 50): ").strip())
        except ValueError as e:
            logger.error(f"Invalid numeric input: {e}")
            continue

        try:
            vm = Machine(name=name, os=os_choice, cpu=cpu, memory=memory, storage=storage)
        except ValidationError as e:
            logger.error(f"Validation error: {e}")
            continue

        logger.info(
            f"Created machine: {vm.name} (OS={vm.os}, CPU={vm.cpu} vCPU, RAM={vm.memory} GB, Storage={vm.storage} GB)"
        )
        machines.append(vm)
        seen_names.add(name)

    return machines


def save_to_json(machine_objects: List[Machine], filepath: str) -> None:
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    data = [m.model_dump() for m in machine_objects]  # pydantic v2
    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)
    logger.info(f"Saved {len(data)} machine(s) to {filepath}")


def install_service() -> None:
    # Skip on non-Linux hosts (Windows Git Bash etc.) to avoid failing the run
    if not sys.platform.startswith("linux"):
        logger.info("Non-Linux host detected; skipping Nginx installation step.")
        return
    # Call the Bash installer. If host OS isn't Linux, the script logs/returns an error.
    try:
        subprocess.run(["bash", "scripts/setup_nginx.sh"], check=True)
        logger.info("Nginx installation script finished successfully.")
    except subprocess.CalledProcessError as e:
        logger.error(f"Nginx installation failed: {e}")


if __name__ == "__main__":
    print("[INFO] Provisioning started. Check 'logs/provisioning.log' for details.")
    vms = get_user_input()
    save_to_json(vms, "configs/instances.json")
    install_service()

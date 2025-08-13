# IPCAP Project - Infrastructure Provisioning & Configuration Automation

A Python-based infrastructure simulator that allows you to create and manage virtual machine configurations with automated Nginx installation capabilities.

---

## Features
🖥️ **Virtual Machine Creation** – Create virtual machines with realistic, predefined CPU and RAM sizes, and choose from supported OS types (Ubuntu/CentOS).  
📝 **Configuration Management** – Persistent storage of VM configurations in JSON format.  
🔧 **Automated Nginx Installation** – Post-provisioning Bash automation simulates service installation.  
📊 **Comprehensive Logging** – All actions and errors are logged to a file; no logs printed to the console except for one startup message.  
🛡️ **Validation** – Ensures only realistic hardware specs can be entered.  

---

## Project Structure


---

## Project Structure
IPCAP-project/
├── configs/
│ └── instances.json # Stores VM configurations
├── logs/
│ └── provisioning.log # Application logs
├── scripts/
│ └── setup_nginx.sh # Bash script for Nginx installation
├── src/
│ ├── machine.py # Machine class definition
│ ├── logger.py # Logger configuration
└── infra_simulator.py # Main program entry point

## Requirements
- Python 3.7+
- Bash shell (for nginx installation script)

## Installation

**1. Clone the repository**
```bash
git clone <repository-url>
cd IPCAP-project

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/IPCAP-project.git
cd IPCAP-project

### 2. Create a virtual environment
python3 -m venv .venv
source .venv/Scripts/activate    # On Git Bash (Windows)

### 3. Install dependencies
pip install -r requirements.txt

## Usage
Run the main application:
python infra_simulator.py

You will see:
[INFO] Provisioning started. Check 'logs/provisioning.log' for details.

All further activity will be logged to logs/provisioning.log.
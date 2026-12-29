Network Intrusion Detection System (IDS)

Project Overview

This project implements a Python-based Network Intrusion Detection System (IDS) designed to monitor TCP network traffic and identify suspicious scanning activities.

The system uses Scapy to inspect packets and customized detection rules to identify potential SYN scans and TCP port scans.

Project Objectives

* Monitor incoming and outgoing TCP traffic.
* Detect suspicious SYN scanning activities.
* Identify possible TCP port scanning activities.
* Generate security alerts.
* Record detected events in a log file.
* Apply configurable detection thresholds.

Technologies Used

* Python
* Scapy
* JSON
* PowerShell
* Visual Studio Code

Project Structure

Task-4-Network-Intrusion-Detection-System/
│
├── dashboard/
├── logs/
│   └── intrusion_alerts.log
├── reports/
│   └── Final_IDS_Assessment_Report.md
├── rules/
│   └── detection_rules.json
├── screenshots/
│   ├── 01-ids-monitoring.png
│   ├── 02-simulated-detection.png
│   ├── 03-detection-rules.png
│   └── 04-intrusion-logs.png
├── src/
│   └── ids.py
├── tests/
│   └── test_detection.py
└── README.md

Detection Capabilities

1. SYN Scan Detection

Identifies potential SYN scanning activities by monitoring TCP SYN packets.

Default threshold:

* 10 SYN packets.
* Within 10 seconds.
* Severity: HIGH.

2. Port Scan Detection

Identifies potential port scanning activities by tracking unique destination ports associated with TCP SYN packets.

Default threshold:

* 10 unique destination ports.
* Within 15 seconds.
* Severity: HIGH.

Alert Management

The system supports:

* Console-based security alerts.
* File-based alert logging.
* Configurable alert display.
* Configurable alert recording.

Testing and Validation

The detection engine was tested using locally generated simulated TCP packets.

The following tests were successful:

* SYN scan detection.
* TCP port scan detection.
* Simulated packet processing.

The live monitoring application was also launched successfully.

How to Run

Install the required dependency:

python -m pip install scapy

Start the IDS:

python .\src\ids.py

Stop monitoring:

CTRL + C

Run the simulated detection test:

python .\tests\test_detection.py

Project Limitations

* Detection currently focuses on TCP scanning behaviour.
* Alerts identify suspicious activity but do not automatically block traffic.
* The application is an educational IDS prototype, not a replacement for enterprise-grade intrusion detection platforms.

Conclusion

The project demonstrates practical network security monitoring, packet inspection, configurable detection rules, security alert generation, and event logging using Python and Scapy.
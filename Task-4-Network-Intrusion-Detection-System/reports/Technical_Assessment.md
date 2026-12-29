FINAL TECHNICAL ASSESSMENT REPORT

Project Title

Network Intrusion Detection System

1. Introduction

The Network Intrusion Detection System project was developed to demonstrate how network traffic can be monitored and analysed to identify suspicious activities.

The solution uses Python and Scapy to inspect TCP packets and detect potential SYN scanning and port scanning behaviour.

2. Project Objectives

The primary objectives were:

1. Develop a network intrusion detection application.
2. Monitor TCP network traffic.
3. Create customized detection rules.
4. Identify suspicious scanning activities.
5. Generate and record security alerts.
6. Validate the detection engine through simulated testing.

3. Tools and Technologies

* Python: Application development.
* Scapy: Network packet inspection.
* JSON: Detection rule configuration.
* PowerShell: Application execution and testing.
* Visual Studio Code: Development environment.

4. Detection Mechanisms

4.1 SYN Scan Detection

The system monitors TCP SYN packets and identifies potential scanning behaviour when the configured packet threshold is reached.

Configuration:

* Threshold: 10 packets.
* Time window: 10 seconds.
* Severity: HIGH.

4.2 Port Scan Detection

The system monitors unique TCP destination ports associated with SYN packets.

Configuration:

* Threshold: 10 unique destination ports.
* Time window: 15 seconds.
* Severity: HIGH.

5. Testing and Results

The detection engine was tested using locally generated simulated TCP packets.

Test	Result
SYN scan detection	Successful
Port scan detection	Successful
Simulated packet processing	Successful
Test execution	PASSED
Live monitoring startup	Successful

The application successfully generated detection alerts during the simulated test.

The live monitoring application also started successfully and displayed its monitoring status.

6. Alert Logging

The application uses a log file named:

intrusion_alerts.log

The logging mechanism records detected security events, including their severity and descriptions.

7. Security Benefits

The developed system demonstrates:

* Identification of suspicious TCP scanning activities.
* Network traffic inspection.
* Configurable security detection rules.
* Security alert generation.
* Security event recording.
* Practical application of Python in network defence.

8. Limitations

The current implementation is an educational prototype.

Its limitations include:

* Detection is focused on TCP scanning activities.
* It does not automatically block suspicious connections.
* It does not provide comprehensive detection of all network attacks.
* Detection accuracy depends on the configured thresholds.

9. Recommendations

Future improvements could include:

* Integrating a graphical monitoring dashboard.
* Adding UDP scanning detection.
* Introducing IP reputation checks.
* Implementing configurable alert severity levels.
* Integrating with enterprise monitoring platforms.
* Adding automated response capabilities.

10. Conclusion

The Network Intrusion Detection System project successfully demonstrates the development of a Python-based network monitoring solution.

The simulated detection tests confirmed that the system could identify the configured SYN scanning and TCP port scanning behaviours.

The project provided practical experience in packet inspection, network monitoring, detection engineering, security logging, and intrusion detection.

Project Status: IMPLEMENTED AND TESTED
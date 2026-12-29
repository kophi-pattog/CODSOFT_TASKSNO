import json
import time
import logging
from pathlib import Path
from collections import defaultdict, deque

from scapy.all import sniff, IP, TCP

BASE_DIR = Path(__file__).resolve().parent.parent
RULES_FILE = BASE_DIR / "rules" / "detection_rules.json"
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(parents=True, exist_ok=True)

with open(RULES_FILE, "r", encoding="utf-8") as file:
    RULES = json.load(file)

logging.basicConfig(
    filename=LOG_DIR / "intrusion_alerts.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

syn_history = defaultdict(deque)
port_history = defaultdict(deque)

alerted_syn_hosts = set()
alerted_port_hosts = set()


def generate_alert(message, severity):
    formatted_message = f"[{severity} ALERT] {message}"

    if RULES["monitoring"]["display_alerts"]:
        print(f"\n{formatted_message}")

    if RULES["monitoring"]["log_alerts"]:
        logging.warning(formatted_message)


def detect_intrusion(packet):
    if IP not in packet or TCP not in packet:
        return

    source_ip = packet[IP].src
    destination_ip = packet[IP].dst
    destination_port = packet[TCP].dport
    flags = int(packet[TCP].flags)
    current_time = time.time()

    is_syn_only = bool(flags & 0x02) and not bool(flags & 0x10)

    if not is_syn_only:
        return

    syn_rule = RULES["syn_scan_detection"]

    if syn_rule["enabled"]:
        history = syn_history[source_ip]
        history.append(current_time)

        while history and current_time - history[0] > syn_rule["time_window_seconds"]:
            history.popleft()

        if (
            len(history) >= syn_rule["threshold"]
            and source_ip not in alerted_syn_hosts
        ):
            generate_alert(
                f"Possible SYN scan from {source_ip} "
                f"towards {destination_ip}. "
                f"SYN packets: {len(history)}",
                syn_rule["severity"]
            )

            alerted_syn_hosts.add(source_ip)

    port_rule = RULES["port_scan_detection"]

    if port_rule["enabled"]:
        history = port_history[source_ip]
        history.append((current_time, destination_port))

        while history and current_time - history[0][0] > port_rule["time_window_seconds"]:
            history.popleft()

        unique_ports = {port for timestamp, port in history}

        if (
            len(unique_ports) >= port_rule["unique_port_threshold"]
            and source_ip not in alerted_port_hosts
        ):
            generate_alert(
                f"Possible port scan from {source_ip} "
                f"towards {destination_ip}. "
                f"Unique destination ports: {len(unique_ports)}",
                port_rule["severity"]
            )

            alerted_port_hosts.add(source_ip)


def start_monitoring():
    print("=" * 55)
    print("NETWORK INTRUSION DETECTION SYSTEM")
    print("=" * 55)
    print("TCP traffic monitoring is active.")
    print("SYN scanning and port scanning detection enabled.")
    print("Press CTRL+C to stop monitoring.")

    try:
        sniff(
            filter="tcp",
            prn=detect_intrusion,
            store=False
        )

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")

    except Exception as error:
        print(f"\nMonitoring error: {error}")


if __name__ == "__main__":
    start_monitoring()
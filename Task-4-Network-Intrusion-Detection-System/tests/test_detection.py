import sys
from pathlib import Path

BASE_DIR = Path(file).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from scapy.all import IP, TCP
from src.ids import detect_intrusion
from src.ids import alerted_syn_hosts, alerted_port_hosts

source_ip = “192.0.2.10”
destination_ip = “192.0.2.20”

print(“Starting simulated IDS detection test…”)

for port in range(1000, 1011):
packet = (
IP(src=source_ip, dst=destination_ip)
/ TCP(dport=port, sport=45000, flags=“S”)
)

detect_intrusion(packet)

assert source_ip in alerted_syn_hosts
assert source_ip in alerted_port_hosts

print(”\nTEST PASSED”)
print(“SYN scan detection: Successful”)
print(“Port scan detection: Successful”)
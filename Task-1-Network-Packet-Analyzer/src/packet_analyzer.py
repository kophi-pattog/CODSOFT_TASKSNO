from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime
import csv
import os

packets_data = []

def analyze_packet(packet):

    if IP in packet:

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst
        packet_size = len(packet)

        if TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"
        elif ICMP in packet:
            protocol = "ICMP"
        else:
            protocol = "Other"

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        packet_info = {
            "Timestamp": timestamp,
            "Source IP": source_ip,
            "Destination IP": destination_ip,
            "Protocol": protocol,
            "Packet Size": packet_size
        }

        packets_data.append(packet_info)

        print("\n========== PACKET CAPTURED ==========")
        print(f"Timestamp: {timestamp}")
        print(f"Source IP: {source_ip}")
        print(f"Destination IP: {destination_ip}")
        print(f"Protocol: {protocol}")
        print(f"Packet Size: {packet_size} bytes")
        print("=====================================")


def save_packets():

    if not packets_data:
        print("\nNo packets were captured.")
        return

    os.makedirs("reports", exist_ok=True)

    filename = "reports/packet_capture.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=packets_data[0].keys()
        )

        writer.writeheader()
        writer.writerows(packets_data)

    print(f"\nResults saved successfully to {filename}")


def main():

    print("====================================")
    print("       NETWORK PACKET ANALYZER      ")
    print("====================================")

    print("\nStarting network packet capture...")
    print("Capturing 20 packets.")
    print("Press CTRL+C to stop early.\n")

    try:
        sniff(
            filter="ip",
            prn=analyze_packet,
            count=20,
            store=False
        )

    except PermissionError:
        print("\nPermission denied. Run VS Code as Administrator.")

    except Exception as error:
        print(f"\nCapture error: {error}")

    finally:
        save_packets()


if __name__ == "__main__":
    main()
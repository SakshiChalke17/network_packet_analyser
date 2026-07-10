from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime

def analyse_packet(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = ""
        info = ""

        if TCP in packet:
            protocol = "TCP"
            info = f"Port {packet[TCP].sport} -> {packet[TCP].dport}"
        elif UDP in packet:
            protocol = "UDP"
            info = f"Port {packet[UDP].sport} -> {packet[UDP].dport}"
        elif ICMP in packet:
            protocol = "ICMP"
            info = "Ping/Echo"
        else:
            protocol = "OTHER"

        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] {protocol} | {src_ip} -> {dst_ip} | {info}")

print("Starting packet capture... Press CTRL+C to stop. \n")
sniff(prn=analyse_packet, store = False, count = 50)
# Network Packet Analyser 

A Python-based network packet analyser built with Scapy that captures and displays live network traffic in real time.

## What it does
- Captures live packets from your network interface
- Identifies packet types: TCP, UDP, ICMP
- Displays source IP, destination IP, protocol, and port numbers
- Timestamps each captured packet

## Technologies Used
- Python 3.12
- Scapy library

## How to Run
1. Install dependencies:
   pip install scapy
2. Run the script:
   python packet_analyser.py
3. Press CTRL+C to stop capture

## Sample Output
[18:52:15] TCP | 10.123.28.116 -> 104.208.16.92 | Port 38638 -> 443
[18:52:15] UDP | 10.123.28.123 -> 224.0.0.251 | Port 5353 -> 5353
[18:52:16] ICMP | 192.168.1.1 -> 10.123.28.116 | Ping/Echo

## Skills Demonstrated
- Network packet analysis
- Python scripting
- TCP/IP protocol understanding
- Real-time traffic monitoring

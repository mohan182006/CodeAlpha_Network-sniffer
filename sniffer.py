from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP
from datetime import datetime

# Packet Counter
packet_count = 0


def process_packet(packet):

    global packet_count

    # Increment Packet Count
    packet_count += 1

    print("\n========================================")

    # Timestamp
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"Packet Number   : {packet_count}")
    print(f"Timestamp       : {current_time}")

    # Check IP Layer
    if packet.haslayer(IP):

        ip_layer = packet[IP]

        source_ip = ip_layer.src
        destination_ip = ip_layer.dst

        # Protocol Mapping
        protocol_map = {
            1: "ICMP",
            6: "TCP",
            17: "UDP"
        }

        protocol = protocol_map.get(ip_layer.proto, "Other")

        print(f"Source IP       : {source_ip}")
        print(f"Destination IP  : {destination_ip}")
        print(f"Protocol        : {protocol}")

        # TCP Information
        if packet.haslayer(TCP):

            tcp_layer = packet[TCP]

            print("Protocol Type   : TCP")
            print(f"Source Port     : {tcp_layer.sport}")
            print(f"Destination Port: {tcp_layer.dport}")

        # UDP Information
        elif packet.haslayer(UDP):

            udp_layer = packet[UDP]

            print("Protocol Type   : UDP")
            print(f"Source Port     : {udp_layer.sport}")
            print(f"Destination Port: {udp_layer.dport}")

        # ICMP Information
        elif packet.haslayer(ICMP):

            print("Protocol Type   : ICMP")

        # Packet Length
        print(f"Packet Length   : {len(packet)} bytes")

        # Payload
        payload = bytes(packet.payload)

        print(f"Payload Preview : {payload[:50]}")


print("========================================")
print("      NETWORK PACKET SNIFFER")
print("========================================")
print("Starting packet capture...\n")

# Start Sniffing
sniff(prn=process_packet, store=False)
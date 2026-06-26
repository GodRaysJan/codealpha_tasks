"""
Project: Basic Network Sniffer
Author: Tayyab Jan
Contact: jant0986@gmail.com | https://github.com/GodRaysJan
Description: A lightweight network traffic capture tool using Scapy to analyze 
             IP, TCP, UDP, and ICMP protocols, extracting source/destination IPs and raw payloads.
"""

from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw

def process_packet(packet):
    """
    Callback function to process and analyze each captured packet.
    """
    # Check if the packet has an IP layer (IPv4)
    if IP in packet:
        ip_src = packet[IP].src
        ip_dst = packet[IP].dst
        protocol_num = packet[IP].proto
        
        # Determine the protocol type based on the transport layer
        if packet.haslayer(TCP):
            protocol = "TCP"
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
            port_info = f"Ports: {src_port} -> {dst_port}"
            
        elif packet.haslayer(UDP):
            protocol = "UDP"
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport
            port_info = f"Ports: {src_port} -> {dst_port}"
            
        elif packet.haslayer(ICMP):
            protocol = "ICMP"
            port_info = "Type: " + str(packet[ICMP].type)
            
        else:
            protocol = f"OTHER ({protocol_num})"
            port_info = ""

        # Display the parsed header information
        print(f"\n[+] {protocol} Packet Captured")
        print(f"    Source IP: {ip_src}")
        print(f"    Destination IP: {ip_dst}")
        if port_info:
            print(f"    {port_info}")

        # Check if the packet contains a Raw payload (e.g., HTTP text, DNS queries)
        if packet.haslayer(Raw):
            # Extract the raw payload bytes
            raw_payload = packet[Raw].load
            
            # Attempt to decode it as standard text, ignore errors for binary data
            try:
                decoded_payload = raw_payload.decode('utf-8', errors='ignore')
                # Truncate to 100 characters to keep the console clean
                print(f"    Payload: {decoded_payload[:100].strip()}...") 
            except Exception as e:
                print(f"    Payload: <Binary Data>")
        print("-" * 60)

if __name__ == "__main__":
    print("[*] Starting Basic Network Sniffer...")
    print("[*] Listening for packets. Press Ctrl+C to stop.\n")
    
    try:
        # sniff() captures the traffic. 
        # prn = the function to apply to each packet.
        # store=False prevents RAM from filling up during long captures.
        sniff(prn=process_packet, store=False)
    except KeyboardInterrupt:
        print("\n[*] Sniffer stopped by user.")
    except PermissionError:
        print("\n[!] ERROR: You must run this script as root/Administrator to capture packets.")
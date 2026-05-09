import scapy.all

def packet_info(packet):
    print(packet.summary())

scapy.all.sniff(prn=packet_info, count=20)
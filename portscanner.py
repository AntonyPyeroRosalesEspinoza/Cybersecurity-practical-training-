import socket

ip = input("Enter the IP address to scan: ")

#print the open or closed ports
for ports in range(1, 65535):

    #(IPV4 = 192.168.1.1, TCP protocol)
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)   
    sock.settimeout(2)

    #connect to a port and verify that it is open
    result = sock.connect_ex((ip, ports))

    if result == 0:
        print("Open port: " + str(ports))
        sock.close()
    else:
        print("Close port: " + str(ports))


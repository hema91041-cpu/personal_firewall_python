import socket
from datetime import datetime

# Blocked ports list
blocked_ports = [21, 23, 25]

print("=== Personal Firewall Started ===")
print("Blocked Ports:", blocked_ports)
print("--------------------------------")

# Create socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = socket.gethostname()
port = 8080   # Test port

try:
    print("Checking port:", port)

    if port in blocked_ports:
        print("Access Denied ❌")
        print("Port", port, "is blocked by firewall")
    else:
        print("Access Allowed ✅")
        print("Port", port, "is open")

    print("Time:", datetime.now())

except Exception as e:
    print("Error:", e)

finally:
    s.close()

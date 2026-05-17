import socket

try:
    target = input("Enter target IP or website: ")

    start_port = int(input("Enter starting port: "))
    end_port = int(input("Enter ending port: "))

    print(f"\nScanning Target: {target}")
    print("-" * 40)

    open_ports = []

    for port in range(start_port, end_port + 1):

        scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        scanner.settimeout(0.5)

        result = scanner.connect_ex((target, port))

        if result == 0:
            print(f"[+] Port {port} is OPEN")
            open_ports.append(port)

        scanner.close()

    print("\nScan Complete!")
    print("-" * 40)

    print(f"Open Ports: {open_ports}")
    print(f"Total Open Ports Found: {len(open_ports)}")

except KeyboardInterrupt:
    print("\nScan stopped by user.")

except socket.gaierror:
    print("\nHostname could not be resolved.")

except ValueError:
    print("\nPlease enter valid port numbers.")

except Exception as e:
    print(f"\nError: {e}")

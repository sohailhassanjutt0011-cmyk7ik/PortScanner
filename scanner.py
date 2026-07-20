import socket
import threading
import time

print("=" * 50)
print("        TCP PORT SCANNER")
print("=" * 50)

# Get user input
host = input("Enter Host (IP or Domain): ")

try:
    target = socket.gethostbyname(host)
except socket.gaierror:
    print("[-] Invalid hostname.")
    exit()

try:
    start_port = int(input("Enter Start Port: "))
    end_port = int(input("Enter End Port: "))
except ValueError:
    print("[-] Please enter valid port numbers.")
    exit()

print("\nScanning Target:", target)
print("Please wait...\n")

# Start timer
start_time = time.time()

# Lock for file writing
lock = threading.Lock()

# Clear previous results
with open("results.txt", "w") as file:
    file.write("TCP Port Scan Results\n")
    file.write("=" * 40 + "\n")
    file.write(f"Target: {host} ({target})\n\n")


def scan_port(port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    try:
        result = sock.connect_ex((target, port))

        if result == 0:
            output = f"[OPEN ] Port {port}"
        else:
            output = f"[CLOSED] Port {port}"

        print(output)

        with lock:
            with open("results.txt", "a") as file:
                file.write(output + "\n")

    except socket.timeout:
        output = f"[TIMEOUT] Port {port}"
        print(output)

        with lock:
            with open("results.txt", "a") as file:
                file.write(output + "\n")

    except Exception as e:
        output = f"[ERROR] Port {port}: {e}"
        print(output)

        with lock:
            with open("results.txt", "a") as file:
                file.write(output + "\n")

    finally:
        sock.close()


threads = []

try:
    for port in range(start_port, end_port + 1):
        thread = threading.Thread(target=scan_port, args=(port,))
        thread.start()
        threads.append(thread)

    for thread in threads:
        thread.join()

except KeyboardInterrupt:
    print("\nScan cancelled by user.")
    exit()

end_time = time.time()

print("\n" + "=" * 50)
print("Scan Completed")
print(f"Time Taken: {end_time - start_time:.2f} seconds")
print("Results saved to results.txt")
print("=" * 50)
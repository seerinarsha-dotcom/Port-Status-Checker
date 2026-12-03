import socket


def validate_port(text):
    """Convert the input to an integer and check that it's a valid port."""
    try:
        port = int(text)
    except ValueError:
        raise ValueError("Port must be a whole number.")
    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535.")
    return port


def check_port(host, port, timeout=1.0):
    """Try to open a connection to host:port and report the result."""
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return "OPEN"
    except socket.timeout:
        return "FILTERED (no response, possibly blocked by a firewall)"
    except OSError:
        return "CLOSED"


def main():
    print("=== Port Status Checker ===")

    host = input("Host to check (press Enter for this computer): ").strip() or "localhost"

    # Confirm the host exists before checking ports
    try:
        socket.gethostbyname(host)
    except socket.gaierror:
        print(f"Could not find host '{host}'. Check the name and try again.")
        return

    try:
        port = validate_port(input("Port number (1-65535): ").strip())
    except ValueError as error:
        print(f"Invalid input: {error}")
        return

    status = check_port(host, port)
    print(f"\nPort {port} on {host} is {status}.")


if __name__ == "__main__":
    main()
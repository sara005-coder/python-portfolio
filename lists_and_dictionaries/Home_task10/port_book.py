#port_book.py
SERVICES = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}


def main():
    known = 0
    unknown_ports = []

    while True:
        text = input("Port (or done): ")

        if text == "done":
            break

        if not text.isdigit():
            print("Not a number.")
            continue

        port = int(text)
        name = SERVICES.get(port, "unknown")
        print(f"{port}: {name}")

        if name == "unknown":
            unknown_ports.append(port)
        else:
            known += 1

    print(f"Known: {known}, Unknown: {len(unknown_ports)}")
    print("Unknown ports:", sorted(unknown_ports))


main()
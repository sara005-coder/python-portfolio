#log_Analayzer.py
ALERT_LIMIT = 3
LOG = """09:01 OK user=sara ip=192.0.2.5
09:02 FAILED user=admin ip=192.0.2.7
09:02 FAILED user=admin ip=192.0.2.7
09:03 FAILED user=root ip=192.0.2.7
09:04 OK user=omar ip=198.51.100.4
09:06 FAILED user=Sara ip=203.0.113.9
09:07 FAILED user=test ip=192.0.2.7
09:09 OK user=admin ip=192.0.2.5
09:12 FAILED user=guest ip=203.0.113.9
09:15 OK user=lina ip=198.51.100.8"""

def get_field(line, name):
    target = name + "="
    start = line.find(target)
    if start == -1:
        return ""
    start += len(target)
    end = line.find(" ", start)
    if end == -1:
        return line[start:]
    return line[start:end]

def get_status(line):
    parts = line.split()
    return parts[1]

def count_status(status):
    count = 0
    for line in LOG.splitlines():
        if get_status(line) == status:
            count += 1
    return count

def show_summary():
    lines = LOG.splitlines()
    print("Lines:", len(lines))
    print("Failed:", count_status("FAILED"))
    print("OK:", count_status("OK"))


def search(keyword):
    matches = 0
    lines = LOG.splitlines()
    for i in range(len(lines)):
        line = lines[i]
        if keyword.lower() in line.lower():
            print(f"{i + 1}: {line}")
            matches += 1
    print("Matches:", matches)


def ip_report(ip):
    failed_count = 0
    for line in LOG.splitlines():
        if get_status(line) == "FAILED" and get_field(line, "ip") == ip:
            time = line.split()[0]
            user = get_field(line, "user")
            print(time, user)
            failed_count += 1
    print(f"Failed logins from {ip}: {failed_count}")
    if failed_count >= ALERT_LIMIT:
        print("ALERT: possible password guessing.")


def mask(word):
    if len(word) <= 2:
        return "*" * len(word)
    return word[0] + "*" * (len(word) - 2) + word[-1]


def show_masked():
    for line in LOG.splitlines():
        user = get_field(line, "user")
        masked_user = mask(user)
        print(line.replace("user=" + user, "user=" + masked_user))


def show_menu():
    print("AUTH LOG ANALYZER")
    print("1. Summary")
    print("2. Search")
    print("3. IP report")
    print("4. Masked log")
    print("q. Quit")


show_menu()
while True:
    choice = input("Choice: ").strip().lower()
    if choice == "1":
        show_summary()
    elif choice == "2":
        kw = input("Keyword: ")
        search(kw)
    elif choice == "3":
        ip_addr = input("IP: ").strip()
        ip_report(ip_addr)
    elif choice == "4":
        show_masked()
    elif choice == "q":
        print("Bye.")
        break
    else:
        print("Unknown choice.")
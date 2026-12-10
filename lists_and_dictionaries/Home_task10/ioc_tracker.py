#ioc_tracker.py

ALERT_LIMIT = 3
LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]
BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


def failed_events():
    """Return a list of the FAILED tuples of LOG."""
    failed = []
    for event in LOG:
        if event[1] == "FAILED":
            failed.append(event)
    return failed


def count_by_ip(events):
    """Return a dictionary: IP -> number of events."""
    counts = {}
    for event in events:
        ip = event[3]
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def users_of(events):
    """Return the set of user names in events."""
    users = set()
    for event in events:
        users.add(event[2])
    return users


def group_by_user(events):
    """Return a dictionary: user -> list of IPs."""
    groups = {}
    for event in events:
        user = event[2]
        ip = event[3]
        if user not in groups:
            groups[user] = []
        groups[user].append(ip)
    return groups


def top_ip(counts):
    """Return a tuple (ip, count) for the largest count.
    Keys are checked in sorted order, and the first one wins a tie."""
    best_ip = None
    best_count = 0
    for ip in sorted(counts):
        if counts[ip] > best_count:  # > (not >=) so the first one wins a tie
            best_ip = ip
            best_count = counts[ip]
    return (best_ip, best_count)



def show_summary():
    """Menu 1: totals."""
    failed = failed_events()
    print("Events:", len(LOG))
    print("Failed:", len(failed))
    print("Unique IPs:", len(count_by_ip(LOG)))
    print("Users with failures:", ", ".join(sorted(users_of(failed))))


def show_counts():
    """Menu 2: failures per IP, ALERT at ALERT_LIMIT or more, then Top."""
    counts = count_by_ip(failed_events())
    for ip in sorted(counts):
        if counts[ip] >= ALERT_LIMIT:
            print(f"{ip}: {counts[ip]} ALERT")
        else:
            print(f"{ip}: {counts[ip]}")
    best_ip, best_count = top_ip(counts)
    print(f"Top: {best_ip} ({best_count})")


def show_user(user):
    """Menu 3: one user's failures and the IPs they came from."""
    groups = group_by_user(failed_events())
    if user in groups:
        ips = groups[user]
        print(f"{user}: {len(ips)} failures from", ", ".join(sorted(set(ips))))
    else:
        print(f"No failures for {user}.")


def show_blocked():
    """Menu 4: block-listed IPs that appear in LOG."""
    seen = []
    for ip in count_by_ip(LOG):
        if ip in BLOCKLIST:
            seen.append(ip)
    print("Block-listed IPs seen:", ", ".join(sorted(seen)))


def watch(ip):
    """Menu 5: add an IP to the watchlist, then show the watchlist."""
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        counts = count_by_ip(LOG)
        print(f"Watching {ip}: {counts.get(ip, 0)} events")
    print("Watchlist:", ", ".join(sorted(watchlist)))


def show_menu():
    """Print the menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


show_menu()
while True:
    choice = input("Choice: ").strip().lower()
    if choice == "q":
        print("Bye.")
        break
    elif choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        name = input("User: ").strip().lower()
        show_user(name)
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        ip = input("IP: ").strip()
        watch(ip)
    else:
        print("Unknown choice.")
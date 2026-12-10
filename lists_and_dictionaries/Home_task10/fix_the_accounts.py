#fix_the_accounts
# fix_the_accounts.py
EVENTS = [("sara", "OK"), ("admin", "FAILED"), ("root", "FAILED"),
          ("admin", "FAILED"), ("sara", "FAILED"), ("admin", "OK"),
          ("omar", "OK")]


def count_failures(events):
    """Return a dictionary: user -> number of failed logins."""
    counts = {}  # FIXED: moved outside the loop so it is not reset on every iteration
    for user, status in events:
        if status == "FAILED":
            counts[user] = counts.get(user, 0) + 1  # FIXED: used get() to avoid KeyError for a new user
    return counts


def locked_users(counts, limit=2):
    """Return a sorted list of users with at least limit failures."""
    locked = []
    for user in counts:
        if counts[user] >= limit:  # FIXED: changed > to >= because "at least limit" includes the limit
            locked.append(user)
    return sorted(locked)  # FIXED: sort() returns None, so use sorted() to return the sorted list


def all_users(events):
    """Return the set of every user in events."""
    users = set()
    for event in events:
        users.add(event[0])  # FIXED: event[0] is the username, event[1] is the status
    return users


counts = count_failures(EVENTS)
for user in sorted(counts):
    print(f"{user}: {counts[user]} failed")
print("Locked:", ", ".join(locked_users(counts)))
users = all_users(EVENTS)
print("Users:", len(users))
print("Never failed:", ", ".join(sorted(users - set(counts))))
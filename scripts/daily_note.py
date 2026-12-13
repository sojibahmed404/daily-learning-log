#!/usr/bin/env python3
"""Write today's learning note. One small real topic per day, from a fixed curriculum."""
import datetime, os, re

START = datetime.date(2026, 12, 13)  # Day 1

TOPICS = [
    ("Linux navigation basics", "pwd, ls -la, cd, mkdir, touch — moving around the terminal and knowing where you are."),
    ("Viewing files: cat, less, head, tail", "cat prints a whole file; less pages through it; head/tail show the first/last lines. tail -f follows a growing log file live."),
    ("Copy, move, delete: cp, mv, rm", "cp copies, mv moves or renames, rm deletes. rm -r deletes a folder; there is no recycle bin in the terminal, so check before pressing Enter."),
    ("File permissions: chmod and ls -l", "Permissions are read/write/execute for owner, group, others. chmod 755 file = rwxr-xr-x. The first character in ls -l shows file type."),
    ("Searching text with grep", "grep 'pattern' file finds matching lines. grep -r searches a whole folder, grep -i ignores case, grep -n shows line numbers."),
    ("Finding files with find", "find . -name '*.txt' finds files by name; find . -type d lists folders; find . -size +10M finds big files."),
    ("Pipes and redirection", "The pipe | sends one command's output into another: ls | grep txt. > writes output to a file, >> appends."),
    ("Processes: ps, top, kill", "ps aux lists running processes; top shows live CPU/memory use; kill <PID> stops a process politely, kill -9 forces it."),
    ("Networking basics: ping, curl, ip", "ping tests if a host is reachable; curl fetches a URL from the terminal; ip a shows my network interfaces and IP addresses."),
    ("SSH basics", "ssh user@host logs into a remote machine securely. Key pairs (ssh-keygen) are safer than passwords; the private key never leaves my machine."),
    ("What is an IP address and a port?", "An IP address identifies a machine; a port identifies a service on it. Common ports: 22 SSH, 80 HTTP, 443 HTTPS, 53 DNS."),
    ("DNS in simple words", "DNS translates names like example.com into IP addresses. dig example.com shows the records; A = IPv4, AAAA = IPv6, MX = mail."),
    ("HTTP methods", "GET reads, POST creates, PUT/PATCH updates, DELETE removes. Status codes: 200 OK, 301 redirect, 404 not found, 500 server error."),
    ("Cookies and sessions", "HTTP is stateless, so servers give the browser a cookie to remember me. Session cookies identify a logged-in user — stealing one can hijack the session."),
    ("SQL injection basics", "If user input is pasted into a SQL query, an attacker can change the query's meaning. Defence: prepared statements / parameterized queries, never string building."),
    ("XSS basics", "Cross-site scripting = attacker JavaScript runs in a victim's browser. Defence: escape output, validate input, use a Content-Security-Policy."),
    ("Password storage: hashing and salting", "Passwords must never be stored in plain text. Store a slow hash (bcrypt/argon2) with a unique salt per user."),
    ("CIA triad", "Confidentiality, Integrity, Availability — the three goals of information security. Every attack breaks at least one of them."),
    ("Phishing red flags", "Urgent language, mismatched sender domain, links that don't match the text, unexpected attachments. Always check the real URL before logging in."),
    ("Nmap basics (own lab only)", "nmap scans ports on a machine I own or have permission to test. nmap -sV detects service versions. Never scan systems without permission."),
    ("Java: classes and objects", "A class is a blueprint; an object is an instance. Fields hold state, methods hold behaviour. new creates an object on the heap."),
    ("Java: ArrayList vs array", "Arrays have fixed size; ArrayList grows automatically. ArrayList<String> list = new ArrayList<>(); list.add(\"x\");"),
    ("Python: lists and dictionaries", "Lists keep order and allow duplicates; dicts map keys to values. d = {'name': 'Sojib'}; d['name'] reads the value."),
    ("Python: functions and return", "def add(a, b): return a + b. A function without return gives None. Small functions are easier to test and reuse."),
    ("DFA vs NFA", "A DFA has exactly one transition per symbol from each state; an NFA may have many or none, plus epsilon moves. They recognize the same languages."),
    ("Regular expressions", "a* = zero or more a; a+ = one or more; a|b = a or b; (ab)+ repeats the pair. Regex describes regular languages."),
    ("Pumping lemma idea", "For long enough strings in a regular language, a middle part can be repeated (pumped) and stay in the language. Used to prove a language is NOT regular."),
    ("CFG basics", "Context-free grammar: variables, terminals, productions like S -> aSb | epsilon. CFGs describe languages like a^n b^n that regex cannot."),
    ("First Fit memory allocation", "Allocate each process in the first free block that is big enough. Leftover space stays as a smaller hole; external fragmentation can still block big processes."),
    ("Best Fit vs Worst Fit", "Best Fit uses the smallest sufficient hole; Worst Fit uses the largest. Neither is always better — it depends on the process sizes."),
    ("Git basics: add, commit, push", "git add stages changes, git commit saves a snapshot with a message, git push uploads commits to GitHub."),
    ("Git branches", "A branch is a movable pointer to a commit. git checkout -b feature creates and switches; merging combines branches back."),
]

def main():
    today = datetime.date.today()
    day = (today - START).days + 1
    if day < 1:
        day = 1
    title, body = TOPICS[(day - 1) % len(TOPICS)]
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    path = f"notes/{today.isoformat()}-{slug}.md"
    if os.path.exists(path):
        print("already exists:", path)
        return
    os.makedirs("notes", exist_ok=True)
    nxt = TOPICS[day % len(TOPICS)][0]
    with open(path, "w") as f:
        f.write(f"# Day {day} — {title} ({today.isoformat()})\n\n{body}\n\n## Tomorrow\n{nxt}\n")
    print("wrote", path)

if __name__ == "__main__":
    main()

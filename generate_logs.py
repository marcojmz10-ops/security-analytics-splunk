import random, ipaddress, datetime

random.seed(42)
N_WEB = 800_000
N_AUTH = 250_000
start = datetime.datetime.now() - datetime.timedelta(days=30)

statuses = [200]*75 + [301]*5 + [302]*5 + [400]*3 + [401]*2 + [403]*2 + [404]*5 + [500]*2 + [502]*1
methods  = ["GET"]*70 + ["POST"]*25 + ["PUT"]*3 + ["DELETE"]*2
paths    = ["/", "/login", "/logout", "/api/v1/orders", "/api/v1/users", "/admin", "/static/app.js", "/static/app.css", "/healthz"]
uas      = [
  "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
  "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
  "Mozilla/5.0 (X11; Ubuntu; Linux x86_64)",
  "curl/7.68.0","Wget/1.20.3","python-requests/2.31.0"
]
countries = ["US","US","US","CA","GB","DE","IN","BR","AU","SG","FR","NL","PL","JP","MX","RU"]
users = ["root","admin","test","ubuntu","oracle","postgres","git","ec2-user","marco","webapp","backup"]

def rand_ip():
    hot = ["45.83.12.34","185.199.110.153","103.21.244.15","196.52.43.77"]
    return random.choice(hot) if random.random() < 0.07 else str(ipaddress.IPv4Address(random.randint(0,2**32-1)))

def ts(i, total):
    delta = datetime.timedelta(seconds=int((i/total)*30*24*3600))
    t = start + delta + datetime.timedelta(seconds=random.randint(-600,600))
    return t.strftime('%d/%b/%Y:%H:%M:%S')

def iso_ts(i, total):
    delta = datetime.timedelta(seconds=int((i/total)*30*24*3600))
    t = start + delta + datetime.timedelta(seconds=random.randint(-600,600))
    return t.replace(microsecond=0).strftime('%Y-%m-%dT%H:%M:%S')

with open("apache_access.log", "w", encoding="utf-8") as f:
    for i in range(N_WEB):
        ip = rand_ip()
        method = random.choice(methods)
        pathx = random.choice(paths)
        status = random.choice(statuses)
        size = random.randint(200, 5000) if status < 400 else random.randint(0, 800)
        ua = random.choice(uas)
        referer = "-" if random.random() < 0.7 else "https://www.google.com"
        ctry = random.choice(countries)
        line = f'{ip} - - [{ts(i,N_WEB)}] "{method} {pathx} HTTP/1.1" {status} {size} "{referer}" "{ua}" ctry="{ctry}"\n'
        f.write(line)

with open("auth_fail.log", "w", encoding="utf-8") as f:
    for i in range(N_AUTH):
        ip = rand_ip()
        user = random.choice(users)
        port = random.choice([22,22,22,2222,2200])
        line = f'{iso_ts(i,N_AUTH)} host=app-01 sshd[{random.randint(1000,9999)}]: Failed password for invalid user {user} from {ip} port {port} ssh2\n'
        f.write(line)

print("Generated: apache_access.log (~800k lines), auth_fail.log (~250k lines)")
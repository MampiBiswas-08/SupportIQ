import re
import time
from functools import wraps

# -------------------------------
# SAFE ML / NLP / DL (SIMULATION)
# -------------------------------
try:
    NLP_MODE = "SAFE"
    ML_MODE = "SAFE"
    DL_MODE = "SAFE"
except Exception:
    NLP_MODE = "SAFE"
    ML_MODE = "SAFE"
    DL_MODE = "SAFE"


# -------------------------------
# CACHE (FIXED INVERSION BUG)
# -------------------------------
cache = {}

def cache_decorator(func):
    @wraps(func)
    def wrapper(*args):
        if args in cache:
            return cache[args], True   # Cache Hit
        result = func(*args)
        cache[args] = result
        return result, False          # Cache Miss
    return wrapper


# -------------------------------
# VALIDATION (REGEX FIXED)
# -------------------------------
TICKET_PATTERN = re.compile(
    r"^TKT-\d+,[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,},(billing|tech|general),(OPEN|CLOSED),\d+$"
)


# -------------------------------
# SERIALIZER VALIDATION FIXED
# -------------------------------
class TicketSerializer:
    def __init__(self, data):
        self.data = data

    def is_valid(self):
        try:
            if len(self.data) != 5:
                return False

            if self.data[2] not in ["billing", "tech", "general"]:
                return False

            if self.data[3] not in ["OPEN", "CLOSED"]:
                return False

            duration = int(self.data[4])
            if duration < 0:
                return False

            return True
        except:
            return False


# -------------------------------
# RECURSION FIXED
# -------------------------------
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# -------------------------------
# OPERATOR OVERLOADING FIXED
# -------------------------------
class Counter:
    def __init__(self, value=0):
        self.value = value

    def __add__(self, other):
        return Counter(self.value + other.value)


# -------------------------------
# OOP ANALYTICS ENGINE
# -------------------------------
class Analytics:
    def __init__(self):
        self.total = 0
        self.valid = 0
        self.invalid = 0
        self.customers = set()
        self.open = 0
        self.closed = 0
        self.total_resolution = 0
        self.categories = {}

    def process(self, records):
        self.total = len(records)

        for rec in records:
            if not TICKET_PATTERN.match(rec):
                self.invalid += 1
                continue

            parts = rec.split(",")  # FIXED SPLIT
            serializer = TicketSerializer(parts)

            if not serializer.is_valid():
                self.invalid += 1
                continue

            self.valid += 1

            customer = parts[1]
            category = parts[2]
            status = parts[3]
            duration = int(parts[4])

            self.customers.add(customer)

            if status == "OPEN":
                self.open += 1
            else:
                self.closed += 1
                self.total_resolution += duration

            # FIXED CATEGORY COUNT
            self.categories[category] = self.categories.get(category, 0) + 1

    def avg_resolution(self):
        if self.closed == 0:
            return 0
        return self.total_resolution / self.closed

    def top_category(self):
        return max(self.categories, key=self.categories.get)


# -------------------------------
# SQL GENERATOR FIXED
# -------------------------------
def generate_sql():
    return (
        "SELECT id, customer, category FROM tickets WHERE "
        "status='OPEN' ORDER BY id LIMIT 5;"
    )


# -------------------------------
# TOKEN (JWT SIMULATION FIXED)
# -------------------------------
SECRET = "secret"

def generate_token(user):
    return f"{user}:{SECRET}"

def verify_token(token):
    try:
        user, sec = token.split(":")
        return sec == SECRET
    except:
        return False


# -------------------------------
# CACHE FUNCTION
# -------------------------------
@cache_decorator
def compute_heavy():
    time.sleep(0.1)
    return "computed"


# -------------------------------
# INPUT DATA
# -------------------------------
data = [
    "TKT-101,user1@test.com,billing,OPEN,0",
    "TKT-102,user2@test.com,tech,CLOSED,60",
    "TKT-103,user1@test.com,billing,CLOSED,65",
    "TKT-104,user3@test.com,general,OPEN,0",
    "TKT-105,user2@test.com,billing,OPEN,0",
    "INVALID_DATA",
]

# -------------------------------
# RUN ANALYTICS
# -------------------------------
analytics = Analytics()
analytics.process(data)

# Cache Call
_, cache_hit1 = compute_heavy()
_, cache_hit2 = compute_heavy()

# Token
token = generate_token("admin")
token_status = "VALID" if verify_token(token) else "INVALID"

# -------------------------------
# FINAL OUTPUT
# -------------------------------
print("=== SUPPORT ANALYTICS REPORT ===")
print(f"Total Tickets: {analytics.total}")
print(f"Valid Tickets: {analytics.valid}")
print(f"Invalid Tickets: {analytics.invalid}")
print(f"Unique Customers: {len(analytics.customers)}")
print(f"Open Tickets: {analytics.open}")
print(f"Closed Tickets: {analytics.closed}")
print(f"Avg Resolution Minutes: {analytics.avg_resolution()}")
print(f"Top Category: {analytics.top_category()}")
print(f"Cache Hit: {'YES' if cache_hit2 else 'NO'}")
print(f"Token Status: {token_status}")
print(f"SQL Preview: {generate_sql()}")
print(f"NLP Mode: {NLP_MODE}")
print(f"ML Mode: {ML_MODE}")
print(f"DL Mode: {DL_MODE}")
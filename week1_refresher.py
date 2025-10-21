# --- A) Variables & f-strings ---
first_name = "Paul"
projects_done = 0
learning_goal = "AI + Marketing Automation"

print(f"Hi {first_name}! Today we're working toward: {learning_goal}.")
projects_done += 1
print("Projects completed so far:", projects_done)
print("-" * 40)
# --- B) Lists, slicing, and loops ---
names = ["Alice", "Ben", "Carla", "Dee", "Joseph"]
names.sort()
print("List alphabetically:", names)

print("Greeting everyone:")
for n in names:
    print(f" - Hello, {n}!")
print("-" * 40)
# --- C) Dictionaries & safe access (.get) ---
campaign = {
    "name": "spring_sale",
    "clicks": 120,
    "impressions": 2500,
    "spend": 120,
    # "conversions": 6  # try commenting/uncommenting this line later
}

ctr = campaign["clicks"] / campaign["impressions"] * 100
cpc = campaign["spend"] / campaign["clicks"]
conversions = campaign.get("conversions", 0)  # safe default if missing
print(f"Campaign: {campaign['name']} | CTR: {ctr:.2f}% | "
    f"CPC: £{cpc:.2f} | Conversions: {conversions}")
print("-" * 40)
# --- D) Functions + basic error handling ---
def safe_divide(a, b, default=0.0):
    """Divide a by b; return default if b is zero or invalid."""
    try:
        return a / b
    except Exception:
        return default

def ctr(clicks: int, impressions: int) -> float:
    """Click-through rate as percentage."""
    return safe_divide(clicks, impressions) * 100
def classify_ctr(rate: float) -> str:
    """Return text label based on CTR performance."""
    if rate >= 5:
        return "strong"
    elif rate >= 2:
        return "ok"
    else:
        return "weak"

def summarize_campaign(name: str, clicks: int, impressions: int) -> str:
    rate = ctr(clicks, impressions)
    label = classify_ctr(rate)
    return f"{name}: CTR = {rate:.2f}% ({label})"


print(summarize_campaign("spring_sale", 120, 2500))
print(summarize_campaign("big_winter_push", 500, 6000))
print(summarize_campaign("test_zero", 10, 0))
print("Edge case (divide-by-zero):", summarize_campaign("test_zero", 10, 0))
print("-" * 40)
# --- E) File I/O (write + read) ---
lines = ["alpha", "beta", "gamma"]
with open("sample.txt", "w", encoding="utf-8") as f:
    for item in lines:
        f.write(item + "\n")

# read it back
with open("sample.txt", "r", encoding="utf-8") as f:
    content = f.read().splitlines()

print("File content:", content)
print("-" * 40)

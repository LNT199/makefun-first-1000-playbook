import os

ENTRY = """Sell one thing: booked office lunches for one food truck. Charge $100 per confirmed booking, paid when the office confirms — 10 bookings is $1,000.
Day 1: pick one truck and get its menu and pitch spot. Your agent lists 60 offices within 5 miles that order team lunch, and drafts each manager a one-page menu plus a $12-a-head tasting offer.
Days 2–3: send the 60 emails from the truck's address. Expect about 20 replies and 12 tastings.
Days 4–7: the agent books the tastings, confirms the lunches and chases payment. 10 offices confirm, the truck pays $100 each: $1,000.
Cost to start: $0 — free agent, free email, free Maps. First step today: ask one truck for its menu."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

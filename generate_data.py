"""
generate_data.py
Run this script to regenerate data/superstore.csv
Usage: python generate_data.py
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
from pathlib import Path

np.random.seed(42)
random.seed(42)

N = 9994

CATEGORIES = {
    "Furniture":       ["Bookcases", "Chairs", "Furnishings", "Tables"],
    "Office Supplies": ["Appliances","Art","Binders","Envelopes","Fasteners",
                        "Labels","Paper","Storage","Supplies"],
    "Technology":      ["Accessories","Copiers","Machines","Phones"],
}

PRODUCTS = {
    "Bookcases":   ["Bush Somerset Collection Bookcase","Sauder Classic Bookcase","SAFCO Arched Bookcase"],
    "Chairs":      ["Hon 5400 Series Task Chairs","Global Ergonomic Chair","Steelcase Leap"],
    "Furnishings": ["Eldon Fold N Roll","Advantus Panel Wall Rack","Howard Miller Pendulum Clock"],
    "Tables":      ["Bretford CR4500 Slim Rectangular","Chromcraft Rectangular Conf Tables","Bevis Round Table"],
    "Appliances":  ["Hoover Commercial Stove","Cuisinart Compact Microwave","Hamilton Beach Refrigerator"],
    "Art":         ["Avery Dennison Marker Set","Sanford Liquid Pencil","Dixon Ticonderoga Pencils"],
    "Binders":     ["Avery Heavy Duty Binders","Cardinal Wirebound Notebooks","Ibico Binding System"],
    "Envelopes":   ["Poly String & Button Envelopes","Staple envelope","Wausau Papers Envelopes"],
    "Fasteners":   ["Advantus Push Pins","Boston Pencil Sharpener","Acme Staple Gun"],
    "Labels":      ["Avery Recycled Tabs Dividers","Mead Pocket Folders","Avery File Folders"],
    "Paper":       ["Xerox 1967","Hammermill Copy Plus Paper","Southworth 25% Cotton Business Paper"],
    "Storage":     ["Rubbermaid Regeneration Wastebasket","Fellowes PB500 Punch","Sturdy Storage Box"],
    "Supplies":    ["Fiskars Adult Scissors","Acme Staple Gun","Eldon Jumbo ProFile"],
    "Accessories": ["Belkin Flash Drive","Plantronics CS510 Headset","Logitech Z-10 Speakers"],
    "Copiers":     ["Canon imageCLASS MF7460","HP LaserJet 3310","Xerox WorkCentre 6505DN"],
    "Machines":    ["Cubify CubeX 3D Printer","HP Designjet T520","Lexmark MX611de"],
    "Phones":      ["Cisco TelePresence System","Motorola Smart Phone","Samsung Galaxy Note 4"],
}

REGIONS = {
    "West":    ["California","Washington","Oregon","Nevada","Arizona","Colorado","Utah","New Mexico","Idaho","Montana"],
    "East":    ["New York","Pennsylvania","Virginia","North Carolina","Georgia","Massachusetts","Florida","New Jersey","Connecticut","Maryland"],
    "Central": ["Texas","Illinois","Ohio","Michigan","Minnesota","Wisconsin","Missouri","Indiana","Iowa","Kansas"],
    "South":   ["Tennessee","Kentucky","Alabama","Mississippi","Arkansas","Louisiana","Oklahoma","South Carolina","West Virginia","Delaware"],
}

SEGMENTS   = ["Consumer", "Corporate", "Home Office"]
SHIP_MODES = ["Standard Class", "Second Class", "First Class", "Same Day"]

def build_dataset(n=N):
    rows = []
    start = datetime(2019, 1, 1)

    for i in range(n):
        cat  = random.choice(list(CATEGORIES.keys()))
        sub  = random.choice(CATEGORIES[cat])
        prod = random.choice(PRODUCTS[sub])
        reg  = random.choice(list(REGIONS.keys()))
        state = random.choice(REGIONS[reg])
        seg   = random.choice(SEGMENTS)
        ship  = random.choice(SHIP_MODES)

        order_date = start + timedelta(days=random.randint(0, 1460))
        ship_date  = order_date + timedelta(days=random.randint(1, 7))

        qty      = random.randint(1, 14)
        price    = round(random.uniform(10, 1500), 2)
        discount = round(random.choice([0, 0, 0, 0.1, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]), 2)
        sales    = round(price * qty * (1 - discount), 2)
        profit   = round(sales * random.uniform(-0.3, 0.4), 2)

        rows.append({
            "Row ID":       i + 1,
            "Order ID":     f"CA-{2019 + i // 2500}-{100000 + i}",
            "Order Date":   order_date.strftime("%Y-%m-%d"),
            "Ship Date":    ship_date.strftime("%Y-%m-%d"),
            "Ship Mode":    ship,
            "Segment":      seg,
            "Customer ID":  f"Customer-{i % 793}",
            "Customer Name": f"Customer Name {i % 793}",
            "Country":      "United States",
            "City":         f"City-{i % 500}",
            "State":        state,
            "Postal Code":  10000 + (i % 90000),
            "Region":       reg,
            "Product ID":   f"Prod-{i % 3000:04d}",
            "Category":     cat,
            "Sub-Category": sub,
            "Product Name": prod,
            "Sales":        sales,
            "Quantity":     qty,
            "Discount":     discount,
            "Profit":       profit,
        })

    return pd.DataFrame(rows)


if __name__ == "__main__":
    Path("data").mkdir(exist_ok=True)
    df = build_dataset()
    out = Path("data/superstore.csv")
    df.to_csv(out, index=False)
    print(f"✅ Generated {len(df):,} rows → {out}")
    print(df.describe())

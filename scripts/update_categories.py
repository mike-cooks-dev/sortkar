"""Reads bombaymusk.com products and writes categories.json for SortKar."""
import json, re, urllib.request, datetime
req = urllib.request.Request("https://bombaymusk.com/products.json?limit=250", headers={"User-Agent": "SortKar"})
products = json.load(urllib.request.urlopen(req, timeout=30))["products"]

def core(title):
    t = re.split(r"\s+[·|]\s+", title)[0]
    t = re.sub(r"[™®]", "", t)
    t = re.sub(r"\b(combo|ice cream spray|gift set)\b", "", t, flags=re.I)
    return re.sub(r"\s+", " ", t).strip()

cats = {"Gift Set": [], "Home Fragrance (Ice Cream Spray)": [], "Combo": []}
perfumes = []
for p in products:
    title, ptype = p["title"], (p.get("product_type") or "")
    tags = [str(x).lower() for x in p.get("tags", [])]
    if "discovery" in title.lower():
        continue
    if "gift" in ptype.lower() or "gift-sets" in tags:
        cats["Gift Set"].append(re.sub(r"[™®]", "", title).strip())
    elif "home-fragrance" in tags or "ice cream" in title.lower():
        cats["Home Fragrance (Ice Cream Spray)"].append(core(title))
    elif "combo" in title.lower():
        cats["Combo"].append(core(title))
    else:
        perfumes.append(core(title))

out = {"updated": datetime.date.today().isoformat(), "categories": cats, "perfumes": perfumes}
json.dump(out, open("categories.json", "w"), indent=1)
print(json.dumps(out, indent=1))

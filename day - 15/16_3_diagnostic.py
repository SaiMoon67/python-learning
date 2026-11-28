import json
try:
    with open("products.json", "r", encoding="utf-8") as f:
        data = json.load(f)
except FileNotFoundError:
    data = []

print(f"В файле было товаров: {len(data)}")
data.append({"name": "масло", "price": 150, "qty": 1})
with open("products.json", "w", encoding="utf-8") as f1:
    json.dump(data, f1, ensure_ascii=False, indent=4)
names = [good["name"] for good in data]
print(f"Товары: {names}")
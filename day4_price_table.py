products = [
    ("Laptop", 2, 45000),
    ("Mouse", 3, 500),
    ("Keyboard", 2, 1200),
    ("Monitor", 1, 8500)
]

print("=" * 55)
print(f"{'PRODUCT':<15}{'QTY':>8}{'PRICE':>12}{'TOTAL':>15}")
print("=" * 55)

grand_total = 0

for name, quantity, price in products:
    total = quantity * price
    grand_total += total

    print(f"{name:<15}{quantity:>8}{price:>12.2f}{total:>15.2f}")

print("=" * 55)
print(f"{'GRAND TOTAL':>35}{grand_total:>20.2f}")
print("=" * 55)
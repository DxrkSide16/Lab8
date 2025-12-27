from decimal import Decimal

raw_input = input().strip().replace(',', '.')

price = Decimal(raw_input)
hryvnias = int(price)
kopecks = int((price * 100) % 100)

print(hryvnias, kopecks)
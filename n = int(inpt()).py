n = int(input())
products = []
for _ in range(n):
    entry = input().strip().split()
    name = " ".join(entry[:-1]) if len(entry) > 2 else entry[0]
    rating = float(entry[-1])
    products.append((name,rating))

products.sort(key=lambda x: x[1],reverse=True)

top_count = min(3,len(products))
for i in range(top_count):
    name,rating = products[i]
    print(name,rating)
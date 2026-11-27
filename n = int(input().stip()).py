n = int(input().strip())
data_dict = {}

for _ in range(n):
    key, val_str = input().split()
    val = float(val_str) if '.' in val_str else int(val_str)
    data_dict[key] = val

values = data_dict.values()
print(f"Smallest value: {min(values)}")
print(f"Largest value: {max(values)}")
n = int(input().strip())
consumer_data = {}

for _ in range(n):
    line = input().split()
    customer_id = int(line[0])
    amounts = [int(x) for x in line[1:]]
    
    total_expenditure = sum(amounts)
    max_single_purchase = max(amounts)
    
    consumer_data[customer_id] = [total_expenditure,max_single_purchase]

print(consumer_data)
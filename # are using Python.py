# are using Python
n = int(input().strip())
club_records = {}
for _ in range(n):
    student_id,club_name = input().split()
    club_records[student_id] = club_name

seen = set()
duplicates = []

for club_name in club_records.values():
    if club_name in seen:
        if club_name not in duplicates:
            duplicates.append(club_name)
    else:
        seen.add(club_name)

if duplicates:
    print(" ".join(duplicates))
else:
    print("No duplicate values")
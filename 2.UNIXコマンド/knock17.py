names = []

with open("popular-names.txt", "r") as f:
    for line in f:
        names.append(line.split()[0])

names = set(names)

for name in sorted(names):
    print(name)
    
# 実行確認 !cut -f 1 popular-names.txt | sort | uniq
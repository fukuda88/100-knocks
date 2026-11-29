from collections import Counter

names = []

with open("popular-names.txt", "r") as f:
    for line in f:
        names.append(line.split()[0])

counts = Counter(names)

for name, count in counts.most_common():
  print(count, name)
  
# 実行確認 !cut -f 1 popular-names.txt | sort | uniq -c | sort -nr
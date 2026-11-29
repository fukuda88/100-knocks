with open("popular-names.txt", "r") as f:
  for i , line in zip(range(10), f):
    line = line.split()[0]
    print(line)
    
# 実行確認 !head -n 10 popular-names.txt | cut -f 1
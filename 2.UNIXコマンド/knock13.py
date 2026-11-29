N = 10

with open("popular-names.txt", "r") as f:
  for i, line in zip(range(N), f):
    line = line.replace("\t", " ")
    print(line, end = "")
    
# 実行確認 !head -n 10 popular-names.txt | tr '\t' ' '
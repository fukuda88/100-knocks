with open("popular-names.txt", "r") as f:
  lines = f.readlines()
  
  lines.sort(key = lambda line: int(line.split()[2]), reverse = True)

  for line in lines:
    print(line, end="")
    
# 実行確認 !sort -k 3,3 -nr popular-names.txt
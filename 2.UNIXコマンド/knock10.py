# 解答1
with open("popular-names.txt", "r") as f:
  lines = f.readlines()
  print(len(lines))
  
#解答2
with open("popular-names.txt", "r") as f:
  cnt = 0
  for line in f:
    cnt += 1
  print(cnt)
  
# 実行確認 !wc -l popular-names.txt
N = 10

with open("popular-names.txt", "r") as f:
  lines = f.readlines()
  for i, line in zip(range(len(lines)), lines):
    if i >= len(lines) - N:
      print(line, end = "")

# 実行確認 !tail -n 10 popular-names.txt
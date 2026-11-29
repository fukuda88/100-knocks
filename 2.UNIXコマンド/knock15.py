N = 10

with open("popular-names.txt", "r") as f:
    lines = f.readlines()

size = len(lines) // N
remainder = len(lines) % N

start = 0

for i in range(N):
    if i < remainder:
        count = size + 1
    else:
        count = size

    end = start + count

    with open(f"part{i+1}.txt", "w") as f:
        f.writelines(lines[start:end])

    start = end
    
# 実行確認 !split -n l/10 popular-names.txt part_
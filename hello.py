from datetime import date
from pathlib import Path

p = Path("about_me.txt")
lines = [line.strip() for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]

print("今天：", date.today())
print("文件：", p.name)
print("非空行数：", len(lines))
for i, line in enumerate(lines, 1):
    print(f"{i}. {line}")
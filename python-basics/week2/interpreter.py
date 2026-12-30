def main():
  m = input("请输入算式: ").split()
  x = round(float(m[0]),1)
  y = m[1]
  z = round(float(m[2]),1)
  if y == "+":
    print(x + z)
  elif y == "-":
    print(x - z)
  elif y == "*":
    print(x * z)
  elif y == "/":
    print(round(float(x / z),1))

main()
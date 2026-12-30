def main():
  x = input("请输入问候语: ")
  x = x.strip().lower()
  if x[:5] == "hello":
    print("$0")
  elif x[:1] == "h":
    print("$20")
  else:
    print("$100")

main()
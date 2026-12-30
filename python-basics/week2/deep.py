def main():
  m = input("What's input: ")
  m = m.strip().lower()
  if m == "42" or m == "forty two" or m == "forty-two":
    print("Yes")
  else:
    print("No")

main()
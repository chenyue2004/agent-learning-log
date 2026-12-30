def main():
  x = input("请输入：")
  print(convert(x))

def convert(text):
  text = text.replace(":)","🙂").replace(":(","🙁")
  return text

main()
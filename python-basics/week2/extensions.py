import os
def main():
  x = input("请输入文件名: ").strip().lower()
  _, ext = os.path.splitext(x)
  match ext:
    case ".gif":
      print("image/gif")
    case ".jpg"|".jpeg":
      print("image/jpeg")
    case ".png":
          print("image/png")
    case ".pdf":
          print("application/pdf")
    case ".txt":
          print("text/plain")
    case ".zip":
          print("application/zip")
    case _:
          print("application/octet-stream")

main()


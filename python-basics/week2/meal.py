def main():
    x = input("输入时间: ")
    y = convert(x)
    if y >= 7 and y <= 8:
        print("breakfast time")
    elif y >= 12 and y <= 13:
        print("lunch time")
    elif y >= 18 and y <= 19:
            print("dinner time")
        


def convert(time):
    hours, minutes = time.split(":")
    h = int(hours)
    m = float(float(minutes) / 60)
    return h + m



main()
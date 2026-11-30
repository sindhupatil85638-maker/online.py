
import sys
def eligible(days):
    return days <= 7 and days >= 0
if __name__ == '__main__':
    print(sys.argv[1], sys.argv[2], eligible(int(sys.argv[3])))

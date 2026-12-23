# Entry polished after a first run.
import re,sys

def main():print(sum(map(int,re.findall(r"took=(\d+)ms",sys.stdin.read()))))

if __name__=="__main__":main()

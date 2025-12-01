import argparse

value = 50

def goL(steps: int):
  global value
  value = (value + steps) % 100

def goR(steps: int):
  global value
  value = (value + steps) % 100

def getCode(args):
  code = 0
  if args.inf != None:
    with open(args.inf, 'r') as f:
      il = f.readline().strip()
      print(il)
      if il[0] == 'L':
        goL(int(il[1:]))
      else:
        goR(int(il[1:]))
      if value == 0:
        code++
  print(code)

def main():
   pars = argparse.ArgumentParser()
   pars.add_argument('-i', '--inf', help="File to parse")
   args = pars.parse_args()
   getCode(args)

if __name__ == '__main__':
  main()

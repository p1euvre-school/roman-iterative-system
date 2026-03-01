from roman.system import RomanIterativeSystem 
import sys


if __name__ == "__main__":
  if len(sys.argv) != 2:
    print("Uso: python main.py <numero>")
    sys.exit(1)

  n = int(sys.argv[1])
  ris = RomanIterativeSystem()
  print("final:", {ris.run(n)})

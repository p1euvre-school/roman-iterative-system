from roman.system import RomanIterativeSystem

for n in range(900, 1001):
    result = RomanIterativeSystem().run(n)
    print(f"{n:4} -> {result}")
```python name=main.py
import random
import time

def hack_the_matrix():
    symbols = "01アイウエオカキクケコサシスセソ"
    print("\n\033[1;32m>>> INITIALIZING NEON MATRIX <<<\033[0m\n")
    time.sleep(0.8)

    for _ in range(20):
        line = "".join(random.choice(symbols) for _ in range(52))
        print(f"\033[32m{line}\033[0m")
        time.sleep(0.04)

    print("\n\033[1;36mACCESS GRANTED\033[0m")
    print("\033[35mWelcome to the digital frontier.\033[0m")

if __name__ == "__main__":
    hack_the_matrix()
```

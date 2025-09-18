def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)

def lcm(a, b):
    return abs(a * b) // gcd(a, b)


def main():

    while True:
        try:
            x = int(input("Enter a value for x: "))
            y = int(input("Enter a value for y: "))


            if x <= 0 or y <= 0:
                print("Please enter positive integers greater than 0.")
            else:
                break
        except ValueError:
            print("Please enter valid integers.")


    result = lcm(x, y)
    print(f"The LCM of {x} and {y} is = {result}")


if __name__ == "__main__":
    main()
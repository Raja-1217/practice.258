def prime(n):
    if n < 2:
        print("Not Prime")
        return

    for i in range(2, n):
        if n % i == 0:
            print("Not Prime")
            return

    print("Prime Number")

n = int(input("Enter a number: "))
prime(n)
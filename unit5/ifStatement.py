# Print all prime numbers between 4 and 32

# Loop through each number from 4 to 32
for num in range(4, 33):
    is_prime = True  # Assume the number is prime

    # Check if num is divisible by any number from 2 up to num-1
    for i in range(2, num):
        if num % i == 0:
            is_prime = False  # num is not prime
            break            # no need to check further

    # If the number is still prime, print it
    if is_prime:
        print(num)

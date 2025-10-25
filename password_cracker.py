# import time

# password = input("Enter your Password")
# start = time.time()
# chars = 'abcdefghijklmnopqrstuvwxyz'
# guess =  []
# for val in range(5):
#     a = [i for i in chars]
#     for y in range(val):
#         a=[x+1 for i in chars for x in a]
#     guess= guess+a
#     if password in guess:
#         break
# end = time.time()
# clock = str(end-start)
 
# print("Your Password is: "+password)
# print("Time taken "+clock)
import itertools
import string
import time

def brute_force(password, max_length):
    # Define the character set to use
    chars = string.ascii_letters + string.digits + string.punctuation
    
    # Initialize the start time
    start_time = time.time()
    
    # Iterate over all possible combinations
    for length in range(1, max_length + 1):
        for attempt in itertools.product(chars, repeat=length):
            # Convert the attempt to a string
            attempt_str = ''.join(attempt)
            
            # Check if the attempt matches the password
            if attempt_str == password:
                # Calculate the elapsed time
                elapsed_time = time.time() - start_time
                
                # Print the result
                print(f"Password found: {password}")
                print(f"Elapsed time: {elapsed_time:.2f} seconds")
                return
            
            # Print the current attempt
            print(f"Attempting: {attempt_str}", end='\r')

password = "size"
max_length = 10
brute_force(password, max_length)


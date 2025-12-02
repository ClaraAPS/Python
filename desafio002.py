import math
import os
import random
import re
import sys


n = int(input().strip())

if n % 2 == 1:  # n is odd
    print("Weird")
elif n % 2 == 0 and 2 <= n <= 5:  # n is even and between 2 and 5
    print("Not Weird")
elif n % 2 == 0 and 6 <= n <= 20:  # n is even and between 6 and 20
    print("Weird")
elif n % 2 == 0 and n > 20:  # n is even and greater than 20
    print("Not Weird")
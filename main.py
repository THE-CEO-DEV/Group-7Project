# main.py - Shared entry point for our Team Project
# Each team member will add ONE line here to import and use their function.
# This file is intentionally shared so we can practice git pull + merge conflicts.

from student1_greeting import get_greeting
print("=== Welcome to our Git Collaboration Project ===")

get_greeting("Jack")

# TODO: Student 2 - import and call add()/subtract() here
from student2_calculator import add, subtract
add(5, 3)
subtract(10, 4)




# TODO: Student 3 - import and call celsius_to_fahrenheit() here
from student3_temperature import celsius_to_fahrenheit
celsius_to_fahrenheit(30)
celsius_to_fahrenheit(97)

# TODO: Student 4 - import and call count_words() here
from student4_wordcount import count_words
count_words("I have successfully graduated from Blossom Academy.")

# TODO: Student 5 - import and call is_palindrome() here
from student5_palindrome import is_palindrome
is_palindrome("Miriam")


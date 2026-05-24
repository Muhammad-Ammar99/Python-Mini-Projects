import string
import random

upper_Char = string.ascii_uppercase
lower_Char = string.ascii_lowercase
numer_Char = string.digits
speci_char = string.punctuation

ran_upper = "".join(random.sample(upper_Char, 4))
ran_lower = "".join(random.sample(lower_Char, 4))
ran_numer = "".join(random.sample(numer_Char, 4))
ran_speci = "".join(random.sample(speci_char, 4))

generate_pass = (ran_lower + ran_numer + ran_upper + ran_speci)

print("".join(random.sample(generate_pass,len(generate_pass))))
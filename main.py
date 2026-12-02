# Define a function named 'print_sports' which will use keyword parameters to print the faveourite sport and season in the correct order. Call the function twice with appropriate parameters to get the expected output.

def print_sports(sport, season):
    print(f"My favourite sport is {sport} and I play it in {season}.")

print_sports(sport="soccer", season="summer")
print_sports(sport="hockey", season="winter")

import random
import sys
import os
import json

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

dictionaries = [
    "adjectives.txt",
    "animals.txt"
]

loaded_words = []

# Load the actual content of the files
for d in dictionaries:
    path = os.path.join(script_dir, "dictionaries", d)
    try:
        with open(path, "r") as f:
            # Using json.load because your files are formatted as ["a", "b"]
            words = json.load(f)
            # Filter out empty strings and normalize to lowercase
            loaded_words.append([w.strip().lower() for w in words if w.strip()])
    except FileNotFoundError:
        sys.exit(f"Error: Dictionary file not found at {path}")
    except json.JSONDecodeError:
        sys.exit(f"Error: {d} is not a valid JSON array. Ensure it looks like [\"word\"]")

def generate(count):
    names = set()
    
    # Calculate max possible combinations
    max_combos = 1
    for l in loaded_words: 
        max_combos *= len(l)
    
    if count > max_combos:
        sys.exit(f"Error: Requested {count} names, but only {max_combos} possible.")

    while len(names) < count:
        # Join random choices from each list with a hyphen (better for URLs/Logins)
        name_parts = [random.choice(l) for l in loaded_words]
        # Adding a random number as discussed earlier for extra uniqueness
        name = "-".join(name_parts) + str(random.randint(10, 99))
        names.add(name)
    
    for name in names:
        # For Ansible to use this, we should only print the name itself
        print(name)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        generate(int(sys.argv[1]))
    else:
        print("Usage: python3 generate.py <count>")
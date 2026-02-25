import random
import sys
import os
import re
import argparse

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
dicts_dir = os.path.join(script_dir, "dictionaries")

def load_dictionary(name):
    """Loads a dictionary file (JSON or JS) and returns a list of words."""
    # Try .js first, then .txt (which was previously JSON)
    js_path = os.path.join(dicts_dir, f"{name}.js")
    txt_path = os.path.join(dicts_dir, f"{name}.txt")
    
    if os.path.exists(js_path):
        try:
            with open(js_path, "r") as f:
                content = f.read()
                # Use regex to find the array content [...]
                # This works for "export const name = [...]"
                match = re.search(r'=\s*(\[[\s\S]*?\])', content)
                if match:
                    # Clean up JS-style strings and comments if necessary
                    # For simple arrays, we can evaluate it carefully or just use regex again
                    array_str = match.group(1)
                    # Convert JS array string to list by extracting words in quotes
                    # This regex matches content inside single or double quotes
                    words = re.findall(r'["\'](.*?)["\']', array_str)
                    return [w.strip().lower() for w in words if w.strip()]
        except Exception as e:
            print(f"Warning: Could not parse JS file {js_path}: {e}", file=sys.stderr)

    if os.path.exists(txt_path):
        try:
            import json
            with open(txt_path, "r") as f:
                words = json.load(f)
                return [w.strip().lower() for w in words if w.strip()]
        except Exception:
            pass

    sys.exit(f"Error: Dictionary '{name}' not found or invalid in {dicts_dir}")

def generate(count, dictionary_names, add_number=False):
    loaded_words = [load_dictionary(name) for name in dictionary_names]
    names = set()
    
    # Calculate max possible combinations
    max_combos = 1
    for l in loaded_words: 
        max_combos *= len(l)
    
    # If numbers are added, the possible combinations increase by 100
    effective_max_combos = max_combos * 100 if add_number else max_combos

    if count > effective_max_combos:
        sys.exit(f"Error: Requested {count} names, but only {effective_max_combos} possible.")

    while len(names) < count:
        # Join random choices from each list with a hyphen
        name_parts = [random.choice(l) for l in loaded_words]
        name = "-".join(name_parts)
        
        if add_number:
            # Adding a random 2-digit number with leading zeros (00-99)
            name += f"-{random.randint(0, 99):02d}"
            
        names.add(name)
    
    for name in names:
        print(name)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate unique usernames.")
    parser.add_argument("count", type=int, help="Number of usernames to generate")
    parser.add_argument("--add-number", "-n", action="store_true", help="Add a random 2-digit number (00-99) to each name")
    parser.add_argument("--dictionaries", "-d", nargs="+", default=["adjectives", "animals"], 
                        help="Names of dictionaries to use (without extension, e.g. -d pokemon-gen-1 pokemon-type)")
    
    args = parser.parse_args()
    generate(args.count, args.dictionaries, args.add_number)
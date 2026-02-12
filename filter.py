# Function to read names from a file
def read_names(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return set(line.strip() for line in file)

# Function to remove names from remove_file that exist in source_file and save the remaining ones
def filter_names(source_file, remove_file, output_file):
    source_names = read_names(source_file)
    remove_names_set = read_names(remove_file)
    
    remaining_names = remove_names_set - source_names  # Remove names found in source file
    
    with open(output_file, 'w', encoding='utf-8') as file:
        file.write('\n'.join(remaining_names))
    
    print(f"Remaining names saved to {output_file}")

# Example usage
source_file = r"C:\Users\hp\Downloads\Ai Insta Profiles.txt"
remove_file = r"C:\Users\hp\Downloads\AI Profiles.txt"
output_file = r"C:\Users\hp\Downloads\remaining_names.txt"  # Output file with remaining names

filter_names(source_file, remove_file, output_file)
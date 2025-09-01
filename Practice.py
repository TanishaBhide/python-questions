def count_vowels_and_consonants(file_path):
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0

    try:
        with open('my_file.txt', 'r') as file:
            text = file.read()
            for char in text:
                if char.isalpha():
                    if char in vowels:
                        vowel_count += 1
                    else:
                        consonant_count += 1
        print(f"Total number of vowels: {vowel_count}")
        print(f"Total number of consonants: {consonant_count}")
    except FileNotFoundError:
        print(f"The file at {file_path} was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage
file_path = 'my_file.txt'  # Replace with your file path
count_vowels_and_consonants(file_path)


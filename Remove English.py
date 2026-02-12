import pandas as pd
import re

# Load CSV file
file_path = "C:/Users/hp/Downloads/Ai4bharath_Punjabi/mapping.csv"  # Update with your file path
df = pd.read_csv(file_path)

# Function to remove English words
def remove_english_words(text):
    if isinstance(text, str):
        return re.sub(r'\b[A-Za-z]+\b', '', text)  # Removes English words
    return text

# Apply function to "transcripts" column
df["transcription"] = df["transcription"].apply(remove_english_words)

# Save the cleaned CSV
output_path = "C:/Users/hp/Downloads/Mapping.csv"  # Update output path
df.to_csv(output_path, index=False)

print("English words removed and new CSV saved!")

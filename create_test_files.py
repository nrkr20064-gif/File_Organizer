import os

# Define the name of our test directory
test_dir = "my_messy_folder"

# Create the folder
os.makedirs(test_dir, exist_ok=True)

# A list of fake files with various extensions
fake_files = [
    "vacation.jpg", "logo.png",       # Images
    "tutorial.mp4", "clip.mkv",       # Videos
    "notes.txt", "report.pdf",        # Documents
    "podcast.mp3",                    # Audio
    "backup.zip",                     # Archives
    "dataset.csv",                    # Data
    "unknown_program.xyz"             # Others
]

# Create each file and put a tiny bit of text inside
for file_name in fake_files:
    file_path = os.path.join(test_dir, file_name)
    with open(file_path, 'w') as f:
        f.write("This is just a dummy test file.")

print(f"Success! Created {len(fake_files)} test files inside '{test_dir}'.")

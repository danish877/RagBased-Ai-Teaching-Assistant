# Convert the videos to mp3
# Convert the videos to mp3
import os
import subprocess
import re

# Create audio folder if not exists
os.makedirs("audios", exist_ok=True)

files = os.listdir("videos")

for file in files:
    filepath = f"videos/{file}"

    # 1) Try to extract number after the word 'Tutorial'
    match = re.search(r'Tutorial\s*(\d+)', file)

    if match:
        tutorial_number = match.group(1)

    else:
        # 2) Try to extract a number from filenames like "Class 6.mp4"
        match = re.search(r'(\d+)', file)
        if match:
            tutorial_number = match.group(1)
        else:
            print(f"No number found, skipping: {file}")
            continue

    # Clean filename (remove extension and special characters)
    clean_name = os.path.splitext(file)[0].strip().replace(" ｜ ", "_").replace(" ", "_")

    output = f"audios/{tutorial_number}_{clean_name}.mp3"

    print(f"Converting: {file} --> {output}")

    subprocess.run(["ffmpeg", "-i", filepath, output])


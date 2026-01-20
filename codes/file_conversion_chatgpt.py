import pandas as pd
from google.colab import drive
from google.colab import files

# Mount Google Drive
drive.mount("/content/drive")

# Load the CSV file from Google Drive
file_path = "/content/drive/My Drive/Data Science/countries-table.csv"
file = pd.read_csv(file_path)

# Convert the CSV to JSON
new = file.to_json(orient='records', indent=4)

# Save the JSON to Google Drive
file_path = "/content/drive/My Drive/Data Science/new.json"
with open(file_path, "w") as json_file:
    json_file.write(new)

print("CSV converted and saved to Google Drive successfully.")

# Download the file locally
with open("new.json", "w") as json_file:
    json_file.write(new)

files.download("new.json")

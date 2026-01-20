import pandas as pd
from google.colab import drive
from google.colab import files

# Mount Google drive
drive.mount("/content/drive")

#Load the CSV file
file_path = "/content/drive/My Drive/Data Science/countries-table.csv"
file = pd.read_csv(file_path)

# Convert the CSV to JSON
new = file.to_json(orient='records', indent=4)

#Save the JSON to Google drive
file_path = "/content/drive/My Drive/Data Science/new.json"
with open(file_path, "w") as json_file:
    json_file.write(new)
    
print("CSV converted to JSON successfully")            

"""
Google Colab:
If you're working in Google Colab, the file is saved in the virtual machine environment 
and not directly to Google Drive.
To save the file to Google Drive:
"""

# Download from Google colab to loacl machine
# Note: File is now saved as new.json on the Google colab

with open("new.json", "w") as json_file:
    json_file.write(new)
       
files.download("new.json")    
    
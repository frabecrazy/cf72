import gspread
from oauth2client.service_account import ServiceAccountCredentials
import statistics
 
# ==== Step 1: Authenticate with Google Sheets ====
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
 
# Load credentials from JSON key file
creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)
 
# ==== Step 2: Open the Google Sheet ====
sheet = client.open("Median_Test").sheet1  # Replace with your sheet name
 
# ==== Step 3: Ask user for 3 values and store them ====
values = []
for i in range(1, 4):
    while True:
        try:
            val = float(input(f"Enter value {i}: "))
            values.append(val)
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
 
# Append each value to Google Sheet
for v in values:
    sheet.append_row([v])
 
print(f"Added values: {values}")
 
# ==== Step 4: Read all data and calculate median ====
scores = sheet.col_values(1)  # Get all values from column A
scores = [float(s) for s in scores if s.strip()]  # Convert to float
 
if scores:
    median_value = statistics.median(scores)
    print(f"Python median of all stored values: {median_value}")
else:
    print("No data found in sheet.")
 
# ==== Step 5: OPTIONAL Google Sheets formula ====
# In Google Sheets, you can get the median by typing:
# =MEDIAN(A:A)
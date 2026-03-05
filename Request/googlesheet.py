import pygsheets

gc = pygsheets.authorize(service_file=r'C:\Users\91739\Downloads\rising-rune-472316-s5-7ebb14b87780.json')

try:
    sh = gc.open("Typeform Data")  # Try opening
except pygsheets.SpreadsheetNotFound:
    sh = gc.create("Typeform Data")  # Create if not found

wks = sh.sheet1

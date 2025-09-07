# Importing necessary module
import csv  # CSV module is used for reading and writing CSV files

def parse_csv(filepath):
    """
    Parses a CSV file and returns a list of dictionaries,
    each representing a row of the file.
    """
    data = []
    with open(filepath, newline='') as csvfile:
        reader = csv.DictReader(csvfile)  # Reads CSV into dictionary format
        for row in reader:
            data.append(row)  # Append each row (as a dictionary) to the data list
    return data
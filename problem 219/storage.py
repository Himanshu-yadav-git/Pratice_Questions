    # Q25. Design a Library Record Maintenance application with classes Book and Library. Support issuing and returning books, and calculate a fine of ₹5 per day for books returned more than 14 days after issue, using the datetime module. Save records to a CSV file, and organise the code into modules (models.py, storage.py, main.py). Explain the project structure. [CO3 · L6]

    # code 

import csv

def load_data(filename):
    try:
        with open(filename,"r") as file:
            data = csv.DictReader(file)

            return list(data)
    except Exception as e:
            print("Exception: ",e)
            return []


def save_data(filename,fieldnames,data):
    try:
        with open(filename,"w", newline="") as file:
            writer = csv.DictWriter(file,fieldnames)

            writer.writeheader()
            writer.writerows(data)
            
    except Exception as e:
        print("Exception: ",e)
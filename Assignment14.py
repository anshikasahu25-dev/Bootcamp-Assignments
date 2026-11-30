
# Create a contacts.csv with Name and Phone columns and 
# at least 5 rows. Read it back with DictReader and print only contacts whose name starts with a letter of your choice.



import csv

# Creating contacts
contacts = [
    ["Anshika", "9876543210"],
    ["Rahul", "9876543211"],
    ["Amit", "9876543212"],
    ["Priya", "9876543213"],
    ["Sneha", "9876543214"]
]

# Writing contacts into CSV file
with open("contacts.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Phone"])
    writer.writerows(contacts)

# Reading contacts from CSV file
with open("contacts.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["Name"].startswith("A"):
            print(row["Name"], row["Phone"])

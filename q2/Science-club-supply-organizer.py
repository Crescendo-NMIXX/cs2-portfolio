# This is just the title
print("Science Club Supply Organizer")

# This is the list of supplies
supplies = ["Glue", "Scissors", "Paper"]

# This displays the original list
print("Original Supplies:")
print(supplies)

# Adds tape to the end of the list
supplies.append("Tape")
print("After Adding Tape:")
print(supplies)

# This inserts markers at index 1
supplies.insert(1, "Markers")
print("After Inserting Markers:")
print(supplies)

# This removes glue from the list
supplies.remove("Glue")
print("After Removing Glue:")
print(supplies)

# This shows the total number of supplies
print("Total Supplies:", len(supplies))

# 8 - Assignment 

def calculate_fine(days, book_type="standard", premium=False):

    if days <= 0:
        fine = 0

    elif book_type == "standard":
        if days <= 5:
            fine = days * 5
        else:
            fine = (5 * 5) + ((days - 5) * 10)

    elif book_type == "reference":
        fine = days * 20

    else:
        print("Invalid book type")
        return 0

    if premium:
        fine = fine - (fine * 0.20)

    return fine


# Test Cases

print("Test Case 1:", calculate_fine(3))
print("Test Case 2:", calculate_fine(7))
print("Test Case 3:", calculate_fine(4, "reference"))
print("Test Case 4:", calculate_fine(6, "standard", True))
print("Test Case 5:", calculate_fine(5, "reference", True))
print("Test Case 6:", calculate_fine(0))

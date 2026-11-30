
# You are designing an automated toll plaza system on an Indian expressway. 
# Write a program that evaluates toll rates using vehicle type, payment method, 
# and festival status.
# Variables: vehicle_type (string), fastag_active (boolean), and is_national_holiday (boolean).



# FASTag Highway Toll Tax Calculator

vehicle_type = "car"
fastag_active = True
is_national_holiday = False

if not fastag_active:
    print("Double toll penalty applied: cash mode")

else:
    if is_national_holiday:
        print("Festive waiver applied: half toll")

    else:
        if vehicle_type == "car":
            print("Toll amount: 100 rupees")

        elif vehicle_type == "suv":
            print("Toll amount: 150 rupees")

        elif vehicle_type == "truck":
            print("Toll amount: 300 rupees")

        else:
            print("Invalid vehicle category")

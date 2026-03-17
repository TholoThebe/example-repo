plane = [100, 300, 700, 900, 750] #List of plane prices
hotel_per_night = {1: 475, 2: 650, 3: 600, 4: 575, 5: 900} #Prices of hotel stay per night

print("Welcome to your Holiday Calculator" + "\n")

print("1. Johannesburg" + "\n" + "2. Tokyo" + "\n" + "3. Milan" + "\n" + "4. Edinburgh" + "\n" + "5. Dubai" + "\n")
#User inputs for choice of city, number of nights and car rental duration.
city_flight = input("Enter number associated with city: ")
num_nights = int(input("Enter number of nights you will be staying: "))
rental_days = int(input("Enter number of days you will be renting a car: "))

def hotel_cost(num_nights): #Function to determine hotel cost
    if city_flight == "1":
        return hotel_per_night.get(1) * num_nights
    elif city_flight == "2":
        return hotel_per_night[2] * num_nights
    elif city_flight == "3":
        return hotel_per_night[3] * num_nights #Reference a value in a dictionary using the key.
    elif city_flight == "4":
        return hotel_per_night.get(4) * num_nights
    elif city_flight == "5":
        return 900 * num_nights
    else:
        print("Please enter a valid option")

def plane_cost(city_flight): #Function to determine plane cost
    if city_flight == "1":
        return plane[0] #Reference an index in list.
    elif city_flight == "2":
        return plane[1]
    elif city_flight == "3":
        return plane[2]
    elif city_flight == "4":
        return plane[3]
    elif city_flight == "5":
        return plane[4]
    else:
        return 0

def car_rental(rental_days): #Function to determine rental car cost
    rental_price = rental_days * 125
    return rental_price

def holiday_cost(num_nights, city_flight, rental_days): #Function to determine total cost of holiday.
    price_of_vacay = hotel_cost(num_nights) + plane_cost(city_flight) + car_rental(rental_days) #Sum of functions based on user inputs.
    return price_of_vacay

print(f"Plane: R " + str(plane_cost(city_flight)))
print(f"Car: R " + str(car_rental(rental_days)))
print(f"Hotel: R " + str(hotel_cost(num_nights)) + "\n")
print(f"The price for this experience is: R " + str(holiday_cost(num_nights, city_flight, rental_days)))


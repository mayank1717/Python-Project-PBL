# Hotel Management System in Python (Enhanced Version)
# Features: Book Rooms, Check Availability, Cancel Booking, Store Details in File

import datetime
import json
import os

class Room:
    def __init__(self, number, room_type, price, is_available=True):
        self.number = number
        self.room_type = room_type
        self.price = price
        self.is_available = is_available

class Hotel:
    def __init__(self, name):
        self.name = name
        self.rooms = []
        self.bookings = []
        self.data_file = "bookings.json"
        self.load_data()

    def add_room(self, number, room_type, price):
        room = Room(number, room_type, price)
        self.rooms.append(room)

    def display_rooms(self):
        print("Available Rooms:")
        for room in self.rooms:
            status = "Available" if room.is_available else "Booked"
            print("Room {} - {} - ${} - {}".format(room.number, room.room_type, room.price, status))

    def save_data(self):
        data = {"bookings": self.bookings}
        with open(self.data_file, "w") as f:
            json.dump(data, f, default=str)

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                data = json.load(f)
                self.bookings = data.get("bookings", [])

    def book_room(self, customer_name, room_number, days):
        for room in self.rooms:
            if room.number == room_number:
                if room.is_available:
                    room.is_available = False
                    check_in = str(datetime.date.today())
                    check_out = str(datetime.date.today() + datetime.timedelta(days=days))

                    booking = {
                        "customer": customer_name,
                        "room": room.number,
                        "days": days,
                        "price": days * room.price,
                        "check_in": check_in,
                        "check_out": check_out
                    }

                    self.bookings.append(booking)
                    self.save_data()

                    print("Room {} booked successfully!".format(room.number))
                    print("Total Cost: ${}".format(booking['price']))
                    return
                else:
                    print("Room is already booked!")
                    return
        print("Room not found!")

    def cancel_booking(self, room_number):
        for room in self.rooms:
            if room.number == room_number:
                if not room.is_available:
                    room.is_available = True

                    for b in self.bookings:
                        if b['room'] == room_number:
                            self.bookings.remove(b)
                            break

                    self.save_data()
                    print("Booking for room {} has been cancelled!".format(room_number))
                    return
                else:
                    print("Room is not booked.")
                    return
        print("Room not found.")

    def view_bookings(self):
        print("All Bookings:")
        if not self.bookings:
            print("No bookings yet!")
            return
        for b in self.bookings:
            print("Customer: {} | Room: {} | Days: {} | Total: ${} | Check-in: {} | Check-out: {}".format(
                b['customer'], b['room'], b['days'], b['price'], b['check_in'], b['check_out']))

# Main Program
hotel = Hotel("Grand Palace Hotel")

# Add rooms
hotel.add_room(101, "Single", 100)
hotel.add_room(102, "Double", 150)
hotel.add_room(103, "Suite", 250)

while True:
    print("------ HOTEL MANAGEMENT SYSTEM ------")
    print("1. View Rooms")
    print("2. Book Room")
    print("3. View Bookings")
    print("4. Cancel Booking")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        hotel.display_rooms()

    elif choice == "2":
        customer = input("Enter customer name: ")
        try:
            room_no = int(input("Enter room number: "))
            days = int(input("Enter number of days: "))
            hotel.book_room(customer, room_no, days)
        except ValueError:
            print("Invalid number. Try again.")

    elif choice == "3":
        hotel.view_bookings()

    elif choice == "4":
        try:
            room_no = int(input("Enter room number to cancel: "))
            hotel.cancel_booking(room_no)
        except ValueError:
            print("Invalid number. Try again.")

    elif choice == "5":
        print("Exiting system...")
        break

    else:
        print("Invalid option. Try again.") (Console-Based)
# Updated & Error-Free Version for Python IDLE

import datetime

class Room:
    def __init__(self, number, room_type, price, is_available=True):
        self.number = number
        self.room_type = room_type
        self.price = price
        self.is_available = is_available

class Hotel:
    def __init__(self, name):
        self.name = name
        self.rooms = []
        self.bookings = []

    def add_room(self, number, room_type, price):
        room = Room(number, room_type, price)
        self.rooms.append(room)

    def display_rooms(self):
        print("Available Rooms:")
        for room in self.rooms:
            status = "Available" if room.is_available else "Booked"
            print("Room {} - {} - ${} - {}".format(room.number, room.room_type, room.price, status))

    def book_room(self, customer_name, room_number, days):
        for room in self.rooms:
            if room.number == room_number:
                if room.is_available:
                    room.is_available = False

                    check_in = datetime.date.today()
                    check_out = check_in + datetime.timedelta(days=days)

                    booking = {
                        "customer": customer_name,
                        "room": room.number,
                        "days": days,
                        "price": days * room.price,
                        "check_in": check_in,
                        "check_out": check_out
                    }

                    self.bookings.append(booking)
                    print("Room {} booked successfully!".format(room.number))
                    print("Total Cost: ${}".format(booking['price']))
                    return
                else:
                    print("Room is already booked!")
                    return
        print("Room not found!")

    def view_bookings(self):
        print("All Bookings:")
        if not self.bookings:
            print("No bookings yet!")
            return
        for b in self.bookings:
            print("Customer: {} | Room: {} | Days: {} | Total: ${} | Check-in: {} | Check-out: {}".format(
                b['customer'], b['room'], b['days'], b['price'], b['check_in'], b['check_out']))

    def checkout(self, room_number):
        for room in self.rooms:
            if room.number == room_number:
                if not room.is_available:
                    room.is_available = True

                    for b in self.bookings:
                        if b['room'] == room_number:
                            self.bookings.remove(b)
                            break

                    print("Room {} checked out successfully!".format(room_number))
                    return
                else:
                    print("Room is not booked.")
                    return
        print("Room not found.")

# Main Program
hotel = Hotel("Grand Palace Hotel")

# Adding sample rooms
hotel.add_room(101, "Single", 100)
hotel.add_room(102, "Double", 150)
hotel.add_room(103, "Suite", 250)

while True:
    print("------ HOTEL MANAGEMENT SYSTEM ------")
    print("1. View Rooms")
    print("2. Book Room")
    print("3. View Bookings")
    print("4. Checkout")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        hotel.display_rooms()

    elif choice == "2":
        customer = input("Enter customer name: ")
        try:
            room_no = int(input("Enter room number: "))
            days = int(input("Enter number of days: "))
            hotel.book_room(customer, room_no, days)
        except ValueError:
            print("Invalid input. Please enter numbers only.")

    elif choice == "3":
        hotel.view_bookings()

    elif choice == "4":
        try:
            room_no = int(input("Enter room number for checkout: "))
            hotel.checkout(room_no)
        except ValueError:
            print("Invalid input. Please enter a valid room number.")

    elif choice == "5":
        print("Exiting system...")
        break

    else:
        print("Invalid choice. Try again.")

buses = []

while True:
    print("\n===== Bus Reservation System =====")
    print("1. Add Bus")
    print("2. Book Seat")
    print("3. View Booking")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        bus = input("Enter Bus Name: ")
        seat = int(input("Enter Total Seats: "))
        buses.append({"bus": bus, "seat": seat})
        print("✅ Bus Added")

    elif choice == "2":
        name = input("Passenger Name: ")
        busname = input("Enter Bus Name: ")

        found = False
        for b in buses:
            if b["bus"] == busname and b["seat"] > 0:
                b["seat"] -= 1
                print("✅ Seat Booked for", name)
                found = True

        if not found:
            print("❌ Bus Full or Not Found")

    elif choice == "3":
        print("\nBus List:")
        for b in buses:
            print(b["bus"], "Seats Left:", b["seat"])

    elif choice == "4":
        print("Exit")
        break

    else:
        print("Invalid Choice")
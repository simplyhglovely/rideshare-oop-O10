from driver_account import DriverAccount
from passenger_account import PassengerAccount
from standard_ride import StandardRide
from premium_ride import PremiumRide
from ride_dispatcher import RideDispatcher


def main():
    print("==========================================")
    print("       RIDESHARE SYSTEM SIMULATION        ")
    print("==========================================\n")

    # 1. Initialize Accounts
    driver = DriverAccount("Mang Juan", "ABC-1234")
    passenger1 = PassengerAccount("Maria Clara")
    passenger2 = PassengerAccount("Crisostomo Ibarra")

    # 2. Top Up Passenger Wallets
    print("--- Wallet Top-Ups ---")
    print(f"[{passenger1.name}]")
    passenger1.top_up_wallet(100.00)

    print(f"\n[{passenger2.name}]")
    passenger2.top_up_wallet(200.00)
    print()

    # 3. Create Ride Requests (Polymorphism in action)
    ride1 = StandardRide(distance_km=10.0)  # Fare: 5.00 + (10 * 1.50) = Php 20.00
    ride2 = PremiumRide(distance_km=15.0, complimentary_snack="Ensaymada & Bottled Water")  # Fare: 15.00 + (15 * 3.00) = Php 60.00

    # Pair each ride with its passenger and the rating they will give the driver
    bookings = [
        {"passenger": passenger1, "ride": ride1, "rating": 5.0},
        {"passenger": passenger2, "ride": ride2, "rating": 4.5},
    ]

    # 4. Process Payments & Collect Valid Rides for the Queue
    approved_rides = []
    print("--- Processing Bookings & Payments ---")
    for booking in bookings:
        passenger = booking["passenger"]
        ride = booking["ride"]
        fare = ride.calculate_fare()

        print(f"\nBooking for {passenger.name} ({ride.__class__.__name__} - {ride.distance_km} km):")
        try:
            passenger.pay_for_ride(fare)
            approved_rides.append(ride)
        except ValueError as e:
            print(f"Booking failed for {passenger.name}: {e}")

    print()

    # 5. Dispatch Approved Rides using RideDispatcher
    dispatcher = RideDispatcher()
    dispatcher.process_ride_queue(approved_rides)

    # 6. Post-Ride Driver Ratings
    print("\n--- Post-Ride Driver Ratings ---")
    for booking in bookings:
        if booking["ride"].is_completed:
            passenger = booking["passenger"]
            rating = booking["rating"]
            driver.add_rating(rating)
            print(f"{passenger.name} rated {driver.name}: {rating} stars")

    # 7. Final System Summary
    print("\n==========================================")
    print("              FINAL SUMMARY               ")
    print("==========================================")
    print(driver.get_rating_info())
    print(f"{passenger1.name} Remaining Balance: Php {passenger1.get_wallet_balance():.2f}")
    print(f"{passenger2.name} Remaining Balance: Php {passenger2.get_wallet_balance():.2f}")


if __name__ == "__main__":
    main()
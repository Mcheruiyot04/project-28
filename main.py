
class Vehicle:
    def __init__(self, capacity):
        self.capacity = capacity


class Bus(Vehicle):
    def __init__(self, capacity, fare_per_person):
        super().__init__(capacity)
        self.fare_per_person = fare_per_person

    def total_fare(self):
        return self.capacity * self.fare_per_person


capacity = int(input("Enter number of passengers: "))
fare = float(input("Enter fare per person: "))

bus = Bus(capacity, fare)
print("Total fare is:", bus.total_fare())
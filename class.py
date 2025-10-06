class Vehicle:
    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self._price = price
        self._mileage = 0
    
    def get_price(self):
        return self._price
    
    def set_price(self, new_price):
        if new_price > 0:
            self._price = new_price
        else:
            print("Price must be positive")
    
    def drive(self, distance):
        self._mileage += distance
        print(f"{self.brand} {self.model} drove {distance} km. Total mileage: {self._mileage} km")
    
    def get_info(self):
        return f"{self.year} {self.brand} {self.model} - ${self._price}"
    
    def honk(self):
        print("Beep beep!")


class ElectricCar(Vehicle):
    def __init__(self, brand, model, year, price, battery_capacity, range_km):
        super().__init__(brand, model, year, price)
        self.battery_capacity = battery_capacity
        self.range_km = range_km
        self._battery_level = 100
    
    def charge(self, percentage):
        self._battery_level = min(100, self._battery_level + percentage)
        print(f"Charging... Battery level now at {self._battery_level}%")
    
    def drive(self, distance):
        battery_used = (distance / self.range_km) * 100
        if battery_used <= self._battery_level:
            self._mileage += distance
            self._battery_level -= battery_used
            print(f"{self.brand} {self.model} drove {distance} km. Battery: {self._battery_level:.1f}%")
        else:
            print(f"Not enough battery! Current level: {self._battery_level:.1f}%")
    
    def get_info(self):
        return f"{self.year} {self.brand} {self.model} (Electric) - ${self._price} | Battery: {self.battery_capacity}kWh | Range: {self.range_km}km"
    
    def honk(self):
        print("Whirrrr beep!")


class SportsCar(Vehicle):
    def __init__(self, brand, model, year, price, top_speed, horsepower):
        super().__init__(brand, model, year, price)
        self.top_speed = top_speed
        self.horsepower = horsepower
    
    def turbo_boost(self):
        print(f"{self.brand} {self.model} activates turbo boost! {self.horsepower}HP unleashed!")
        print(f"Top speed: {self.top_speed} km/h")
    
    def get_info(self):
        return f"{self.year} {self.brand} {self.model} (Sports) - ${self._price} | {self.horsepower}HP | Top Speed: {self.top_speed}km/h"
    
    def honk(self):
        print("VROOOM VROOOM!")


regular_car = Vehicle("Toyota", "Camry", 2022, 25000)
print(regular_car.get_info())
regular_car.drive(150)
regular_car.honk()
print()

tesla = ElectricCar("Tesla", "Model 3", 2024, 45000, 75, 500)
print(tesla.get_info())
tesla.drive(200)
tesla.charge(30)
tesla.honk()
print()

ferrari = SportsCar("Ferrari", "F8 Tributo", 2023, 280000, 340, 710)
print(ferrari.get_info())
ferrari.turbo_boost()
ferrari.drive(100)
ferrari.honk()
print()

print("Demonstrating polymorphism:")
vehicles = [regular_car, tesla, ferrari]
for vehicle in vehicles:
    vehicle.honk()
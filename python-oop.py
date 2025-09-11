class Vehicle:
    """Abstract base class representing a vehicle."""
    
    # Class attribute (shared by all instances)
    vehicle_count = 0
    
    def __init__(self, make, model, year, weight):
        # Instance attributes
        self.make = make
        self.model = model
        self.year = year
        self.weight = weight
        self._mileage = 0  # Encapsulated attribute (protected)
        self.__logbook = self._generate_logbook()  # Encapsulated attribute (private)
        
        Vehicle.vehicle_count += 1
    
    def _generate_logbook(self):
        """Generate a simple logbook number """
        return f"{self.make[:3]}{self.model[:3]}{self.year}{Vehicle.vehicle_count:04d}"
    
    # Abstract method (to be implemented by subclasses)
    def start_engine(self):
        raise NotImplementedError("Subclasses must implement start_engine()")
    

    def drive(self, km):
        if km > 0:
            self._mileage += km
            return f"Driven {km} km. Total mileage: {self._mileage}"
        return "Distance must be positive"
    
    # Getter method for encapsulated attribute
    def get_mileage(self):
        return self._mileage
    
    # Getter method for private attribute
    def get_logbook(self):
        return self.__logbook
    
    # Setter method for private attribute with validation
    def set_logbook(self, new_logbook):
        if len(new_logbook) >= 10:
            self.__logbook = new_logbook
        else:
            print("Logbook number must be at least 10 characters long")
    
    # Special method override
    def __str__(self):
        return f"{self.year} {self.make} {self.model}"
    
    # Class method
    @classmethod
    def get_vehicle_count(cls):
        return cls.vehicle_count

# =============================================================================
# 2. INHERITANCE - Creating specialized vehicle types 
# =============================================================================
class Car(Vehicle):
    """Car class inheriting from Vehicle."""
    
    def __init__(self, make, model, year, weight, fuel_type, doors):
      
        super().__init__(make, model, year, weight)
    
        self.fuel_type = fuel_type
        self.doors = doors
        self._is_engine_on = False  
    
 
    def start_engine(self):
        self._is_engine_on = True
        return f"{self.make} {self.model} engine started with {self.fuel_type}"
    
    def stop_engine(self):
        self._is_engine_on = False
        return f"{self.make} {self.model} engine stopped"
    
   
    def drive(self, km):
        if not self._is_engine_on:
            return "Cannot drive - engine is off"
        return super().drive(km)
    
   
    def honk(self):
        return "Honking horn!"

class PublicTransport(Vehicle):
    """Public transport vehicle class inheriting from Vehicle."""
    
    def __init__(self, make, model, year, weight, route, capacity):
        # Call parent constructor
        super().__init__(make, model, year, weight)
        
        self.route = route  
        self.capacity = capacity
        self._current_passengers = 0
        self._is_engine_on = False
    
    # Implementing the abstract method
    def start_engine(self):
        self._is_engine_on = True
        return f"{self.make} {self.model} engine started for route {self.route}!"
    
    def stop_engine(self):
        self._is_engine_on = False
        return f"{self.make} {self.model} engine stopped"
    
    # Method overriding
    def drive(self, km):
        if not self._is_engine_on:
            return "Cannot drive - engine is off"
        # Vehicles with more passengers are slower
        if self._current_passengers > self.capacity * 0.8:  # Overloaded
            km = km * 0.7  # Reduced efficiency when overloaded
        return super().drive(km)
    
    # Additional methods specific to Public Transport
    def board_passengers(self, count):
        if self._current_passengers + count <= self.capacity:
            self._current_passengers += count
            return f"{count} passengers boarded. Current: {self._current_passengers}"
        return "Cannot board - exceeds capacity"
    
    def alight_passengers(self, count):
        if self._current_passengers - count >= 0:
            self._current_passengers -= count
            return f"{count} passengers alighted. Current: {self._current_passengers}"
        return "Cannot alight - not enough passengers"

class MotorcycleTaxi(Vehicle):
    """Motorcycle taxi class inheriting from Vehicle."""
    
    def __init__(self, make, model, year, weight, engine_size, has_storage):
        # Call parent constructor
        super().__init__(make, model, year, weight)
        # Additional attributes specific to Motorcycle Taxi
        self.engine_size = engine_size
        self.has_storage = has_storage  # Storage for carrying goods
        self._is_engine_on = False
    
    # Implementing the abstract method
    def start_engine(self):
        self._is_engine_on = True
        return f"{self.make} {self.model} engine started!"
    
    def stop_engine(self):
        self._is_engine_on = False
        return f"{self.make} {self.model} engine stopped"
    
    # Method overriding
    def drive(self, km):
        if not self._is_engine_on:
            return "Cannot drive - engine is off"
        if self.has_storage:
            km = km * 0.85  # Storage reduces efficiency slightly
        return super().drive(km)
    
    # Additional method specific to Motorcycle Taxi
    def navigate_traffic(self):
        if self._is_engine_on:
            return "Navigating through city traffic!"
        return "Cannot navigate - engine is off"

# =============================================================================
# 3. POLYMORPHISM - Using different vehicle types interchangeably
# =============================================================================
def test_vehicle(vehicle):
    """Demonstrate polymorphism by working with any vehicle type."""
    print(f"\nTesting {vehicle}:")
    print(vehicle.start_engine())
    print(vehicle.drive(50))
    
    # Check if the vehicle has specific methods
    if hasattr(vehicle, 'honk'):
        print(vehicle.honk())
    if hasattr(vehicle, 'navigate_traffic'):
        print(vehicle.navigate_traffic())
    if hasattr(vehicle, 'board_passengers'):
        print(vehicle.board_passengers(5))
    
    print(vehicle.stop_engine())

# =============================================================================
# 4. ENCAPSULATION - Demonstrating protected and private attributes
# =============================================================================
class VehicleInventory:
    """Class demonstrating encapsulation with private class attributes."""
    
    __inventory = []  # Private class attribute
    
    @classmethod
    def add_vehicle(cls, vehicle):
        if isinstance(vehicle, Vehicle):
            cls.__inventory.append(vehicle)
            return f"Added {vehicle} to inventory"
        return "Can only add Vehicle objects to inventory"
    
    @classmethod
    def get_inventory_size(cls):
        return len(cls.__inventory)
    
    @classmethod
    def list_inventory(cls):
        return cls.__inventory.copy()  # Return a copy to protect the original

# =============================================================================
# DEMONSTRATION OF ALL CONCEPTS
# =============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("KENYAN VEHICLE MANAGEMENT SYSTEM - OOP CONCEPTS DEMONSTRATION")
    print("=" * 60)
    
    # Create vehicles of different types common in Kenya
    car = Car("Toyota", "Noah", 2022, 1500, "petrol", 4)
    public_transport = PublicTransport("Nissan", "Urvan", 2020, 2500, "Nairobi-Thika", 14)
    motorcycle_taxi = MotorcycleTaxi("Bajaj", "Boxer", 2021, 150, 150, True)
    
    # Demonstrate inheritance and abstraction
    print("\n1. INHERITANCE AND ABSTRACTION:")
    print(f"Car: {car}")
    print(f"Public Transport: {public_transport}")
    print(f"Motorcycle Taxi: {motorcycle_taxi}")
    
    
    # Demonstrate polymorphism
    print("\n2. POLYMORPHISM:")
    vehicles = [car, public_transport, motorcycle_taxi]
    for vehicle in vehicles:
        test_vehicle(vehicle)
    
    # Demonstrate encapsulation
    print("\n3. ENCAPSULATION:")
    print(f"Car mileage (via getter): {car.get_mileage()}")
    print(f"Car logbook (via getter): {car.get_logbook()}")
    
    # Using setter with validation
    car.set_logbook("NEWLOGBOOK123")  # Valid
    print(f"New logbook: {car.get_logbook()}")
    car.set_logbook("SHORT")  # Invalid - will print error message
    
    # Demonstrate class attributes and methods
    print("\n4. CLASS ATTRIBUTES AND METHODS:")
    print(f"Total vehicles created: {Vehicle.get_vehicle_count()}")
    
    # Demonstrate inventory system with encapsulation
    print("\n5. INVENTORY SYSTEM (ENCAPSULATION):")
    print(VehicleInventory.add_vehicle(car))
    print(VehicleInventory.add_vehicle(public_transport))
    print(VehicleInventory.add_vehicle(motorcycle_taxi))
    print(f"Inventory size: {VehicleInventory.get_inventory_size()}")
    
    # Show inventory contents
    print("\nInventory contents:")
    for vehicle in VehicleInventory.list_inventory():
        print(f"  - {vehicle}")
    
    print("\n" + "=" * 60)
    print("OOP CONCEPTS DEMONSTRATION COMPLETE")
    print("=" * 60)
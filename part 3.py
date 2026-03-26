class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change):
        self.current_speed = max(0, min(self.maximum_speed, self.current_speed + change))

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours

def main():
    car = Car("ABC-123", 142)
    car.travelled_distance = 2000
    car.current_speed = 60
    car.drive(1.5)
    print(f"New distance (Expected 2090): {car.travelled_distance} km")

if __name__ == "__main__":
    main()
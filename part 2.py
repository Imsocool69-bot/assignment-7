class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change_of_speed):
        self.current_speed += change_of_speed
        
        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed
        elif self.current_speed < 0:
            self.current_speed = 0

def main():
    new_car = Car("ABC-123", 142)
    for change in [30, 70, 50]:
        new_car.accelerate(change)
    print(f"Speed (Expected 142): {new_car.current_speed} km/h")
    new_car.accelerate(-200)
    print(f"Speed after brake (Expected 0): {new_car.current_speed} km/h")
if __name__ == "__main__":
    main()
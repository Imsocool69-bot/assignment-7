import random

class Car:
    def __init__(self, reg, m_speed):
        self.registration_number = reg
        self.maximum_speed = m_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change):
        self.current_speed = max(0, min(self.maximum_speed, self.current_speed + change))

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours

def main():
    cars = [Car(f"ABC-{i}", random.randint(150, 200)) for i in range(1, 11)]
    finish_line = 10000
    race_on = True
    
    while race_on:
        for car in cars:
            car.accelerate(random.randint(-10, 15))
            car.drive(1)
            if car.travelled_distance >= finish_line:
                race_on = False
    print(f"{'Reg':<8} | {'Max':<8} | {'Final Spd':<10} | {'Distance'}")
    print("-" * 45)
    for c in cars:
        print(f"{c.registration_number:<8} | {c.maximum_speed:<5} | {c.current_speed:<10.1f} | {c.travelled_distance:<10.1f}")

if __name__ == "__main__":
    main()
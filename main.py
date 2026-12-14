from garage import *

def choose_car(garage1) -> Vehicle:
    car = None
    x = False
    while not x:
        garage1.get_all_cars()

        car = garage1.find_car(str(input("enter car id: ")).strip())
        if not isinstance(car, Vehicle):
            print("try again")
        else:
            x = True
    return car
    
    
if __name__ == "__main__":
    garage1 = Garage(capacity = 5)
    car1 = Vehicle(car_id="01", model="Civic", mass_kg=1200.0, gearbox=Gearbox([0.0, 3.5, 2.0, 1.5, 1.0]), v_max= 55, max_engine_force=1500.0)
    garage1.add_car(car1)
    
    car = choose_car(garage1)

    while True:
        print("Position:", car.position_x, "Speed:", car.speed_mps, "Gear:", car.gearbox.curent_gear)

        answer = input("shift gear? (press enter to skip): ")
        if answer: 
            shift = int(input("1-shift_down, 2-shift_up\nEnter number: "))
            if shift == 1:
                car.gearbox.shift_down()
                print("shifted to {} gear".format(car.gearbox.curent_gear))
            elif shift == 2:
                car.gearbox.shift_up()
                print("shifted to {} gear".format(car.gearbox.curent_gear))

        try:
            time = int(input("time (0 to stop program): "))
        except ValueError as e:
            print(e)
            break
        
        if time == 0:
            print("closing program...")
            break
        try:    
            throttle = float(input("throttle(0.0 - 1.0): "))
        except ValueError as e:
            throttle = 0
        if throttle > 1.0:
            throttle = 0

        car.drive_step(time = time, throttle = throttle)
        print()

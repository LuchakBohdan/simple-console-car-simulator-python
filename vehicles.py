from transmission import Gearbox
class Vehicle():
    def __init__(self, 
                 car_id: str, model: str, 
                 mass_kg: float, gearbox: Gearbox, v_max, max_engine_force: float):
        self.car_id = car_id.strip()
        self.model = model.strip()
        if mass_kg < 0:
            mass_kg *= -1
        elif mass_kg == 0:
            raise ValueError ("0kg mass is impossible!")
        self.mass_kg = mass_kg
        self.gearbox = gearbox
        self.v_max = v_max
        self.max_engine_force = max_engine_force
        self.speed_mps: float = 0.0
        self.position_x: float = 0.0
    
    def drive_step(self, time: float, throttle: float):
        if time < 0.0:
            time *= -1
        try:
            # max speed for current gear
            # максимальна швидкість для включеної передачі
            v_max_g = self.v_max / self.gearbox.get_current_ratio()
        except ZeroDivisionError as e:
            print('neutral gear is enabled')
            v_max_g = self.v_max
            
        # RESISTANCE FORCES (If no resistance is added, the car will never stop after releasing the gas pedal)
        # СИЛИ ОПОРУ (Якщо не створити опору, автомобіль ніколи не зупиниться після того, як водій відпустить педаль газу)

        # tire rolling resistance coefficient on asphalt
        # коефіцієнт опору кочення шин по асфальту
        k_roll = 0.015 
            
        # free fall acceleration in meters per second^2
        # прискорення вільного падіння в метрах на секунду в квадраті
        g = 9.81 
            
        # aerodynamic drag coefficient of air (depends on the square of the current speed)
        # коефіцієнт аеродинамічного опору повітря (залежить від квадрата поточної швидкості)
        k_drag = 0.4 
        
        #тягова сила
        tractive_force = self.max_engine_force * throttle * self.gearbox.get_current_ratio()

        if self.speed_mps != 0 or tractive_force != 0:
            # resistance_formula           
            # формула опору
            resistance_force = k_roll * self.mass_kg * g + k_drag * self.speed_mps * self.speed_mps

            # рівнодійна сила
            resultant_force = tractive_force - resistance_force 

            # Acceleration according to Newton’s second law
            # Прискорення за другим законом Ньютона
            acceleration = resultant_force / self.mass_kg 
                
            # this formula ensures that, during resistance braking, the speed will come to a standstill at zero and will not become negative, and also that the maximum speed for the gear will not be exceeded
            # ця формула гарантує, що під час гальмування опором швидкість зупиниться на нулі й не стане від’ємною а також що не буде перевищено максимальну швидкість для передачі
            new_speed = max(0.0, min(self.speed_mps + acceleration * time, v_max_g)) 
                
            self.position_x = self.position_x + ((self.speed_mps + new_speed) / 2) * time
            self.speed_mps = new_speed

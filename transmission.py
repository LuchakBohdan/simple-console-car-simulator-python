class Gearbox:
    def __init__(self, gear_ratios: list):
        if gear_ratios == []:
            gear_ratios = [0.0, 1.0] #simple gearbox with 1 gear
        self.gear_ratios = gear_ratios
        self.curent_gear = int(0)

    def shift_up(self) -> int:
        if self.curent_gear == len(self.gear_ratios) - 1:
            return False
        self.curent_gear += 1
        return self.curent_gear

    def shift_down(self) -> int:
        if self.curent_gear == 0:
            return False
        self.curent_gear -= 1
        return self.curent_gear
        
    def get_current_ratio(self) -> float:
        return self.gear_ratios[self.curent_gear]
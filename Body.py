class Body:
    def __init__(self, mass, heat_capacity, temperature):
        if mass <= 0:
            raise ValueError("Mass must be greater than 0")
        if heat_capacity <= 0:
            raise ValueError("Heat capacity must be greater than 0")
        if temperature < 0:
            raise ValueError("Temperature must be 0 or greater")

        self.mass = float(mass)
        self.heat_capacity = float(heat_capacity)
        self.temperature = float(temperature)

    def add_heat(self, heat):
        delta_t = heat / (self.mass * self.heat_capacity)
        new_temperature = self.temperature + delta_t
        if new_temperature < 0:
            raise ValueError("Temperature cannot drop below 0")
        self.temperature = new_temperature
        return self.temperature


if __name__ == "__main__":
    body = Body(100, 0.15, 200)
    print(body.add_heat(20))
    print(body.add_heat(-40))
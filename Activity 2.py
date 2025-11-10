class vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage
modelx = vehicle(240,10)
modeld = vehicle(150,20)
print("Model max speed", modelx.max_speed)
print("Model mileage", modelx.mileage)
print("Model max speed", modeld.max_speed)
print("Model mileage", modeld.mileage)
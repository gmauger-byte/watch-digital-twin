class watch:
    def __init__(self, brand, color, type):
        self.type = type
        self.color = color
        self.brand = brand
    def display(self):
        print(f"Brand: {self.brand}, Color: {self.color}, type: {self.type}")
    
    def set_time(self, hour, minute, second):
        self.hour = hour
        self.minute = minute
        self.second = second
        print(f"Time set to {self.hour}, {self.minute}, {self.second}")
        if self.hour > 12:
            print("Time is in PM")
        if self.hour <= 12:
            print("Time is in AM")
        if self.hour > 24 or self.minute > 60 or self.second > 60:
            print ("Invalid Time")

class DigitalWatch(watch):
    def __init__(self, brand, color, type, battery):
        super().__init__(brand, color, type)
        self.battery = battery
    def display(self):
        super().display()
        print(f"Battery: {self.battery}")
    def set_time(self, hour, minute, second):
        self.hour = hour
        self.minute = minute
        self.second = second
        super().set_time(hour, minute, second)
        print("Digital watch time set")
        if self.hour > 12:
            print("Time is in PM")
        if self.hour <= 12:
            print("Time is in AM")
        if self.hour > 24 or self.minute > 60 or self.second > 60:
            print ("Invalid Time")

#usage
fossil = watch("fossil", "black", "analog")
def display_watch(watch_instance):
    watch_instance.display()
    display_watch(fossil)
fossil.set_time(6, 30, 0)
GSHOCK = DigitalWatch("Casio", "red", "digital", "CR2025")
def set_time(watch_instance):
    watch_instance.set_time(GSHOCK, 10, 30, 45)
set_time(watch)
set_time(DigitalWatch)

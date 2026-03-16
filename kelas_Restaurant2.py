class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print("Nama Restoran:", self.restaurant_name)
        print("Jenis Masakan:", self.cuisine_type)

    def open_restaurant(self):
        print(self.restaurant_name + " sekarang buka!")

    def set_number_served(self, banyak):
        self.number_served = banyak
    
    def increment_number_served(self, tambah):
        self.number_served += tambah

restaurant= Restaurant("Ampera Kito", "Padang")

# Misalnya Restaurant buka pukul 06.00 WIB
restaurant.describe_restaurant()
restaurant.open_restaurant()

print("Pelanggan yang dilayani pada pukul 06.00 WIB :", restaurant.number_served)

restaurant.number_served = 30
print("Pelanggan yang dilayani pada pukul 12.00 WIB : ", restaurant.number_served)

restaurant.set_number_served(45)
print("pelanggan yang dilayani pada pukul 15.00 WIB :", restaurant.number_served)

restaurant.increment_number_served(20)
print("pelanggan yang dilayani pada pukul 17.00 WIB :", restaurant.number_served)

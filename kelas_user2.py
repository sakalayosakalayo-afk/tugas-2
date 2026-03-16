class User:
    def __init__(self, first_name, last_name, age, email, status):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.status = status
        self.login_attempts = 0

    def describe_user(self):
        print("Nama:", self.first_name, self.last_name)
        print("Umur:", self.age)
        print("Email:", self.email)
        print("status:", self.status)

    def greet_user(self):
        print("Halo", self.first_name + "! Selamat datang kembali.")
    
    def increment_login_attempts(self):
        self.login_attempts += 1
    
    def reset_login_attempts(self):
        self.login_attempts = 0

# Membuat beberapa instance user
user1 = User("Wahyu", "Hidayah", "19 tahun", "wahyu@email.com", "Belum Menikah")

user1.describe_user()
user1.greet_user()
print()

user1.increment_login_attempts()
user1.increment_login_attempts()
user1.increment_login_attempts()
print("percobaan login hari ini : ", user1.login_attempts)


user1.reset_login_attempts()
print("percobaan login setelah di reset : ", user1.login_attempts)
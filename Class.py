class Car:
	def __init__(self, brand, model, year):
		self.brand = brand
		self.model = model
		self.year = year

	def display_info(self):
		print(f"Car:{self.brand} Model:{self.model} year:{self.year}")

Car1 = Car("Toyota", "Innova", "2021")
Car2 = Car("Wolkswagen", "Polo GT", "2022")

Car1.display_info()
Car2.display_info()
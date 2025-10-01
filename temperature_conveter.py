# ===== TASK 3: Temperature Converter =====
# Create a custom TemperatureError exception
# The function should convert Celsius to Fahrenheit and raise TemperatureError if:
# - Temperature is below absolute zero (-273.15°C)
# - Temperature is above the surface of the sun (5500°C)
# If input is not a number, raise ValueError with message "Error: invalid temperature"
# Keep asking until a valid temperature is entered

print("=== Task 3: Temperature Converter ===")
print("Enter temperature in Celsius (must be between -273.15°C and 5500°C)\n")


class TemperatureError(Exception):
	def __init__(self, message = "Temperature is out of normal range of -273.15°C to 5500°C"):
		self.message = message
		super().__init__(self.message)

def convert_temperature(prompt):
	should_convert = True

	while should_convert:
		try:
			celsius = float(input(prompt))
			if type(celsius) != float:
				raise ValueError
			elif celsius < -273.15 or celsius > 5500:
				raise TemperatureError
			else: 
				should_convert = False
				temperature_in_fahrenheit = (celsius * 9/5) + 32
				return temperature_in_fahrenheit

		except ValueError:
			print("Error:Invalid Temperature")
		except TemperatureError:
			print("Temperature is out of normal range of -273.15°C to 5500°C")
		except Exception:
			print("oops! something went wrong")

celsius = convert_temperature("Enter temperature in Celsius: ")
fahrenheit = (float(celsius) * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")
print()

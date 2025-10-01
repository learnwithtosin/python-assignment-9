# ===== TASK 1: Password Validator =====
# Create a custom WeakPasswordError exception
# The function should validate password strength and raise WeakPasswordError if:
# - Password is less than 8 characters
# - Password doesn't contain at least one digit
# If input is empty, raise ValueError with message "Error: password cannot be empty"
# Keep asking until a valid password is entered

print("=== Task 1: Password Validator ===")
print("Password must be at least 8 characters and contain at least one digit\n")

class WeakPasswordError(Exception):
	def __init__(self, message = "Your password is too weak. Must be 8 chcaracters or more and contain one digit."):
		self.message = message
		super().__init__(self.message)

def validate_password(prompt):
	accept_password = True

	while accept_password:
		try:
			password = input(prompt)
			if password == "":
				raise ValueError
			elif len(password) < 8:
				raise WeakPasswordError
			elif not any(char.isdigit() for char in password):
				raise WeakPasswordError
			else:
				accept_password = False
				return password
		except ValueError:
			print("Error: password cannot be empty")
		except WeakPasswordError:
			print("Your password is too weak. Must be 8 chcaracters or more and contain one digit.")
		except Exception:
			print("oops! an error occured")




password = validate_password("Enter your password: ")
print(f"Password accepted: {'*' * len(password)}")
print()

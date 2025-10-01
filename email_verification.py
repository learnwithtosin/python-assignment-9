# ===== TASK 2: Email Validator =====
# Create a custom InvalidEmailError exception
# The function should validate email format and raise InvalidEmailError if:
# - Email doesn't contain exactly one '@' symbol
# - Email doesn't contain at least one '.' after the '@'
# If input is empty, raise ValueError with message "Error: email cannot be empty"
# Keep asking until a valid email is entered

print("=== Task 2: Email Validator ===")
print("Email must contain '@' and a domain with '.'\n")

class InvalidEmailError(Exception):
	def __init__(self, message = "Invalid email format. Please check the example and try again!"):
		self.message = message
		super().__init__(message)


def validate_email(prompt):
	valid_email = True
	while valid_email:
		try:
			mail = input(prompt)
			if mail == "":
				raise ValueError
			elif "@" not in mail:
				raise InvalidEmailError
			elif mail[-4] != ".":
				raise InvalidEmailError
			else:
				return f"Your email is {mail}"
		except ValueError:
			print("Your email input is invalid!")
		except InvalidEmailError:
			print("Invalid email format. Please check the example and try again!")
		except Exception:
			print("oops! something went wrong.")


email = validate_email("Enter your email: ")
print(f"Email accepted: {email}")
print()

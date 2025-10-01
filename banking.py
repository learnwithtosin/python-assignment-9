# ===== TASK 4: Bank Account Withdrawal System =====
# Create TWO custom exceptions:
# - InsufficientFundsError: raised when withdrawal amount exceeds balance
# - InvalidTransactionError: raised when amount is negative or zero
# 
# The function should:
# - Accept prompt, current balance, and minimum balance (for overdraft protection)
# - Validate withdrawal amount is a valid number (raise ValueError if not)
# - Check if amount is positive (raise InvalidTransactionError if not)
# - Check if withdrawal would bring balance below minimum (raise InsufficientFundsError if so)
# - Return the withdrawal amount if valid
# - Keep asking until valid input

print("=== Task 1: Bank Account Withdrawal System ===")
print("Current Balance: $1000.00")
print("Minimum Balance: $100.00\n")

class InsufficientFundsError(Exception):
	def __init__(self, message = "Withdrawal amount exceeds your balance!"):
		self.message = message
		super().__init__(self.message)

class InvalidTransactionError(Exception):
	def __init__(self, message = "Invalid amount. Amount to withdraw must be greater than 0!"):
		self.message = message
		super().__init__(self.message)


def process_withdrawal(prompt, balance, min_balance):
	should_withdraw = True

	while should_withdraw:
		try:
			amount = input(prompt)
			if float(amount) > balance:
				raise InsufficientFundsError
			else:
				should_withdraw = False
				return amount
		except ValueError:
			print("Error: wrong input")
		except InsufficientFundsError:
			print("Withdrawal amount exceeds your balance!")
		except InvalidTransactionError:
			print("Invalid amount. Amount to withdraw must be greater than 0!")
		except Exception:
			print("oops! an error occured")



amount = process_withdrawal("Enter withdrawal amount: $", 1000.00, 100.00)
print(f"Withdrawal successful: ${amount}")
print(f"New balance: ${1000.00 - float(amount)}")
print()


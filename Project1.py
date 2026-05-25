# Simple Python calculator supporting multiple operations (keyboard input)
import argparse


def get_number(prompt):
	while True:
		try:
			return float(input(prompt))
		except ValueError:
			print("Invalid input. Please enter a numeric value.")


def perform_operation(a, b, op):
	if op == '+':
		return a + b
	if op == '-':
		return a - b
	if op == '*':
		return a * b
	if op == '/':
		if b == 0:
			raise ZeroDivisionError("Division by zero is not allowed.")
		return a / b
	if op == '%':
		if b == 0:
			raise ZeroDivisionError("Modulo by zero is not allowed.")
		return a % b
	if op == '**' or op == '^':
		return a ** b
	raise ValueError(f"Unsupported operation: {op}")


def interactive_mode():
	ops = {
		'1': '+',
		'2': '-',
		'3': '*',
		'4': '/',
		'5': '%',
		'6': '**'
	}

	while True:
		print('\nChoose an operation:')
		print(' 1) Addition (+)')
		print(' 2) Subtraction (-)')
		print(' 3) Multiplication (*)')
		print(' 4) Division (/)')
		print(' 5) Modulo (%)')
		print(' 6) Exponentiation (**)')
		print(' q) Quit')

		choice = input('Enter choice: ').strip()
		if choice.lower() == 'q':
			print('Goodbye!')
			break
		op = ops.get(choice)
		if not op:
			print('Invalid choice, please select a valid option.')
			continue

		a = get_number('Enter the first number: ')
		b = get_number('Enter the second number: ')
		try:
			result = perform_operation(a, b, op)
		except ZeroDivisionError as e:
			print('Error:', e)
			continue
		print('Result:', result)


def demo_mode():
	samples = [
		(5, 3, '+'),
		(5, 3, '-'),
		(5, 3, '*'),
		(5, 0, '/'),
		(10, 3, '%'),
		(2, 8, '**')
	]
	for a, b, op in samples:
		try:
			res = perform_operation(a, b, op)
			print(f'{a} {op} {b} = {res}')
		except Exception as e:
			print(f'{a} {op} {b} -> Error: {e}')


def main():
	parser = argparse.ArgumentParser(description='Simple calculator')
	parser.add_argument('--demo', action='store_true', help='Run demo operations and exit')
	args = parser.parse_args()

	if args.demo:
		demo_mode()
	else:
		interactive_mode()


if __name__ == '__main__':
	main()
import sys

def main():
	if len(sys.argv) < 2:
		print("Usage: python3 main.py <input_file>")
		sys.exit(1)

	input_file = sys.argv[1]

	lines = []
	try:
		with open(input_file, "r") as f:
			lines = [line.strip() for line in f.readlines()]
	except FileNotFoundError:
		print(f"Error: File '{input_file}' not found.")
		sys.exit(1)
	except Exception as e:
		printt(f"Error: {e}")
		sys.exit(1)
	
	print(f"part 1: {part_1(lines)}")
	print(f"part 2: {part_2(lines)}")


def part_1(barcodes: list[str]) -> int:
	"""
	sum the the minimum instruction lengths per barcode
	"""
	total = 0
	for barcode in barcodes:
		# print(f"barcode: {barcode}")
		min_length = get_minimum_instruction_length(barcode)
		# print(f"= {min_length}")
		total += min_length
	return total


def part_2(barcodes: list[str]) -> int:
	return get_minimum_instruction_length("".join(barcodes))

def get_minimum_instruction_length(barcode: str) -> int:
	for n in range(1, len(barcode)):
		instructions = list(barcode[:n])
		valid = True
		for i in range(n, len(barcode), n):
			subsequence = barcode[i:]
			if len(subsequence) >= n:
				subsequence = barcode[i:i+n]
			for j in range(len(subsequence)):
				if instructions[j] == subsequence[j]:
					continue
				if instructions[j] == "?":
					# then subsequence must be a required instruction
					instructions[j] = subsequence[j]
					continue
				if instructions[j] != "?" and subsequence[j] == "?":
					continue
				valid = False
		if not valid:
			continue
		return n
	return len(barcode)


if __name__ == "__main__":
	main()



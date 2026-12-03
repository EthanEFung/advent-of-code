import sys

def main():
	if len(sys.argv) < 2:
		print("Usage: python3 main.py <input_file>")
		sys.exit(1)

	input_file = sys.argv[1]

	lines = []
	try:
		with open(input_file, 'r') as f:
			lines = f.readlines()
	except FileNotFoundError:
		print(f"Error: File '{input_file}' not found.")
		sys.exit(1)
	except Exception as e:
		print(f"An error occurred: {e}")
		sys.exit(1)

	print(f"part 1: {part_1(lines)}")
	print(f"part 2: {part_2(lines)}")


def part_1(lines: list[str]) -> int:
	n_rows = len(lines)
	n_cols = len(lines[0])
	total_squares = 0
	side = 1
	while side < n_rows and side < n_cols:
		for i in range(0, n_rows-side, 1):
			for j in range(0, n_cols-side, 1):
				corner_indices = [
					(i       , j       ), # top left
					(i       , j + side), # top right
					(i + side, j + side), # bottom right
					(i + side, j       ), # bottom left
				]
				if all(lines[x][y] == '#' for x, y in corner_indices):
					total_squares += 1
				
		side += 1 
	
	return total_squares


def part_2(lines: list[str]) -> int:
	"""
	Part 2 expands the definition of squares to include "rotated squares"

	How would I find the corners of a rotated square?
	Given side x, and delta d such that 0 < d < x we can calculate the 
	coordinates of the four sides by applying d to each corner of a "base"
	square.

	The only difference from part 1 is generating side - 1 lists of square
	coordinates for every base coordinate.

	"""
	n_rows = len(lines)
	n_cols = len(lines[0])
	total_squares = 0
	side = 1
	while side <= n_rows and side < n_cols:
		for i in range(0, n_rows-side, 1):
			for j in range(0, n_cols-side, 1):
				for corner_indices in generate_square_coordinates(side, i, j):
					if all(lines[x][y] == '#' for x, y in corner_indices):
						total_squares += 1
		side += 1
	
	return total_squares


def generate_square_coordinates(side: int, base_row_index: int, base_col_index) -> list[list[tuple[int, int]]]:
	square_indices = []
	for delta in range(0, side, 1):
		corner_indices = [
			(base_row_index, base_col_index + delta), # top left
			(base_row_index + delta, base_col_index + side), # top right
			(base_row_index + side, base_col_index + side - delta), # bottom right
			(base_row_index + side - delta, base_col_index       ), # bottom left
		]
		square_indices.append(corner_indices)
	return square_indices


if __name__ == "__main__":
	main()

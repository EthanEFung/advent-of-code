import sys

def main():
	if len(sys.argv) != 2:
		print("provide input path as an argument to the script")
		exit(1)
		return
		
	input_path = sys.argv[1]
	top = get_sorted_ids(input_path)
	print(f"part 1: {part_1(top)}")
	print(f"part 2: {part_2(top)}")


def part_1(top: list[int]) -> int:
	return top[0] * top[1] * top[2]


def part_2(top: list[int]) -> int:
	n = len(top)
	return top[n-1] * top[n-2] * top[n-3]


def get_sorted_ids(path: str) -> list[int]:
	counts = {}
	with open(path, "r") as file:
		lines = file.readlines()
		for line in lines:
			id = int(line.strip())
			count = counts.get(id, 0)
			counts[id] = count + 1

	best = 0
	for id, count in counts.items():
		if count > best:
			best = count

	frequencies = {}
	for id, count in counts.items():
		freq = frequencies.get(count, [])
		freq.append(id)
		frequencies[count] = freq

	top = []
	for freq in range(best, 0, -1):
		if freq in frequencies:
			top = top + frequencies[freq]
	return top


if __name__ == "__main__":
	main()

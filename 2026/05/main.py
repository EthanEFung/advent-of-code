import re
import sys
from collections import deque
from collections.abc import Callable

def main():
	keys = sys.stdin.read().strip().split()
	print(f"part_1: {part_1(keys)}")
	print(f"part_2: {part_2(keys)}")

def part_1(keys: list[str]) -> int:
	"""
	We are looking for every number they can reach with
	_at most_ three button presses.

	We have to create functions that given x produce y

	Once we have the functions, we have to spin up a procedure that will check
	if 3 buttons have been pressed if not then it will look over the available
	functions and try each one and add to a set of 'generated' numbers. Then
	they will add to a work queue the subprocess that will do the same.

	runtime O(n^3)

	"""
	queue = deque()
	buttons = {}
	for key in keys:
		button = create_button(key)
		buttons[key] = button
		queue.append((0, key, 0))

	numbers = set([0])
		
	while len(queue) > 0:
		x, key, pressed = queue.popleft()
		y = buttons[key](x)
		if y in numbers or pressed >= 3:
			continue
		numbers.add(y)
		for k in keys:
			queue.append((y, k, pressed+1))
	
	return sum(numbers)


def part_2(keys:list[str]) -> int:
	queue = deque()
	buttons = {}
	for key in keys:
		button = create_button(key)
		buttons[key] = button
		queue.append((0, key))

	numbers = set([0])
	while len(queue) > 0:
		x, key = queue.popleft()
		y = buttons[key](x)
		if y in numbers or y > 9999:
			continue
		numbers.add(y)
		for k in keys:
			queue.append((y, k))
	
	return sum(numbers)


def create_button(key: str) -> Callable[[int], int]:
	input_ints = [int(n) for n in re.findall(r"\d+", key)]
	match key:
		case "[bksp]":
			return lambda x: x // 10
		case "[oct]":
			return lambda x: int(oct(x).removeprefix('0o'))
		case s if "*" in s:
			y = input_ints[0]
			return lambda x: x * y
		case s if "/" in s:
			y = input_ints[0]
			return lambda x: x // y
		case s if "->" in s:
			old_digit, new_digit = input_ints[0], input_ints[1]
			return lambda x: int(str(x).replace(str(old_digit), str(new_digit)))
		case s if len(input_ints) > 0:
			y = input_ints[0]
			return lambda x: x * 10 + y
		case _:
			raise Exception(f"unknown key: {key}")


if __name__ == "__main__":
	main()

import sys

def main():
	input = [line.strip() for line in sys.stdin]
	locations = list(map(parse_expression, input))
	print(f"part 1: {part_1(locations)}")

class Location:
	name: str
	kind: str
	at: list[int]
	between: list[str]
	from_loc: tuple[list[int], str]


def part_1(locations: list[Location]) -> list[int]:
	directions = {}
	for loc in locations:
		directions[loc.name] = loc

	shovel_coor = None
	def find(loc_name: str):
		loc = directions[loc_name]
		if hasattr(loc, "at"):
			return loc
		match loc.kind:
			case "from_loc":
				rel, other = loc.from_loc
				other_loc = find(other)
				loc.at = [rel[0]+other_loc.at[0], rel[1]+other_loc.at[1]]
			case "between":
				a = find(loc.between[0])
				b = find(loc.between[1])
				loc.at = [(a.at[0]+b.at[0])//2, (a.at[1]+b.at[1])//2]
		return loc
	return find("SHOVEL").at


def parse_expression(expr: str) -> (str, Location):
	loc = Location()
	words = expr.split()
	loc.name = words[0]
	match expr:
		case s if "is at" in s:
			loc.kind = "at"
			loc.at = [int(coor) for coor in words[-1].split(",")]
		case s if "is between" in s:
			loc.kind = "between"
			loc.between = [words[-3], words[-1]]
		case s if "is" in s and "from" in s:
			loc.kind = "from_loc"
			loc.from_loc = ([int(coor) for coor in words[2].split(",")], words[-1])
		case _:
			raise Exception(f"Unknown expression: {expr}")
	return loc


if __name__ == "__main__":
	main()

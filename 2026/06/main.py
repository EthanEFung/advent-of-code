import sys
from collections import deque
from math import isqrt

type AdjList = dict[str, set[str]]

def main():
	input = [line.strip() for line in sys.stdin]

	adj_list = {}
	for expression in input:
		node, adjacencies = parse_expression(expression)
		if node not in adj_list:
			adj_list[node] = set()
		for adj in adjacencies:
			if adj not in adj_list:
				adj_list[adj] = set()
			adj_list[adj].add(node)
			adj_list[node].add(adj)

	corners = []
	for node, edges in adj_list.items():
		if len(edges) == 2:
			corners.append(node)

	print(f"part 1: {part_1(adj_list, corners)}")
	print(f"part 2: {part_2(adj_list, corners)}")


def part_1(adj_list: AdjList, corners: list[str]) -> str:
	"""
	knowing that the grid is a square with an odd number of
	lights, we can determine traversing from the corners
	will have different distances _except_ the middle.

	This means that the one node that is equa-distance to
	the four corners will be the middle
	"""
	m = isqrt(len(adj_list)) - 1
	nodes_at_distance = find_nodes_at_distance(m, corners[0], adj_list)
	for i in range(1, 4):
		nodes_at_distance = nodes_at_distance & find_nodes_at_distance(m, corners[i], adj_list)
	if len(nodes_at_distance) != 1:
		raise Exception(f"Incorrect algorithm {nodes_at_distance}")
	return next(iter(nodes_at_distance), None)


def find_nodes_at_distance(dist: int, src: str, adj_list: AdjList) -> set[str]:
	queue = deque([(src, 0)])
	travelled = set([src])
	result = set()
	while len(queue) > 0:
		curr, covered = queue.popleft()
		if covered == dist:
			result.add(curr)
		elif covered > dist:
			continue
			
		for other in adj_list[curr]:
			if other in travelled:
				continue
			travelled.add(other)
			queue.append((other, covered+1))

	return result


def part_2(adj_list: AdjList, corners: list[str]) -> tuple[int, int]:
	m = isqrt(len(adj_list)) # length of the squares edge

	grid = [[None for _ in range(m)] for _ in range(m)]
	
	# pick one corner as an arbitrary top left
	grid[0][0] = corners[0]

	# find the corner opposite on the diagonal. Of the three other corners, it
	# will be at a manhattan distance of 2 * (m - 1) from the corner set at the
	# top left
	opposite = next(iter(find_nodes_at_distance(2 * (m-1), corners[0], adj_list)), None)
	grid[m-1][m-1] = opposite

	# now we will arbitrarily assign the other two corners .. there's a more
	# elegant way, but I lack the mental fortitude to change it.
	grid[m-1][0] = corners[1] if corners[1] != opposite else corners[2]
	grid[0][m-1] = corners[2] if corners[2] != opposite and corners[2] != grid[m-1][0] else corners[3]

	# in this orientation build out the grid
	for row in range(m):
		for col in range(m):
			if grid[row][col]:
				continue
			tl_dist = manhattan_dist((0, 0), (col, row))
			tr_dist = manhattan_dist((m-1, 0), (col, row))
			bl_dist = manhattan_dist((0, m-1), (col, row))
			br_dist = manhattan_dist((m-1, m-1),(col, row))

			# 
			grid[row][col] = next(iter(
				find_nodes_at_distance(tl_dist, grid[0][0], adj_list) &
				find_nodes_at_distance(tr_dist, grid[0][m-1], adj_list) &
				find_nodes_at_distance(bl_dist, grid[m-1][0], adj_list) &
				find_nodes_at_distance(br_dist, grid[m-1][m-1], adj_list)
			), None)

	# the issue is that there is an implicit fixed offset for x, y
	light_1_coor = (47, 30)
	light_2_coor = (29, 59)
	light_3_coor = (56, 35)
	delta        = (None, None)

	versions = [
		grid,                                         # no transformations
		[row[::-1] for row in grid],                  # flipped horizontally
		grid[::-1],                                   # flipped vertically
		[list(col) for col in zip(*grid)],            # reflected on the diaganol
		[list(col) for col in zip(*grid[::-1])][::-1] # reflected on the anti-diagonal
	]

	for ver in versions:
		rotations = [
			ver,                                    # 0 degrees
			[list(col) for col in zip(*ver[::-1])], # 90 degrees clockwise
			[row[::-1] for row in ver[::-1]],       # 180 degrees
			[list(col) for col in zip(*ver)][::-1], # 90 degrees counter clockwise
		]
		for g in rotations:
			col, row = find_coor("1", g)
			light_x, light_y = light_1_coor
			delta = (light_x-col, light_y-row)

			x1, y1 = offset(light_1_coor, delta)
			x2, y2 = offset(light_2_coor, delta)
			x3, y3 = offset(light_3_coor, delta)

			if x1 < 0 or x1 >= m or x2 < 0 or x2 >= m or x3 < 0 or x3 >= m:
				continue
			if y1 < 0 or y1 >= m or y2 < 0 or y2 >= m or y3 < 0 or y3 >= m:
				continue

			if g[y1][x1] == '1' and g[y2][x2] == '2' and g[y3][x3] == '3':
				result = find_coor("2026", g)
				return (result[0] + delta[0], result[1] + delta[1])
	raise Exception("HAHA N00B! YOU'RE NOT SMART ENOUGH FOR THIS!!")


def find_coor(light: str, grid: list[list[str]]) -> tuple[int, int]:
	for r, row in enumerate(grid):
		for c, val in enumerate(row):
			if val == light:
				return (c, r)


def offset(coor: tuple[int, int], delta: tuple[int, int]) -> tuple[int, int]:
	cx, cy = coor
	dx, dy = delta
	return (abs(cx - dx), abs(cy - dy))


def parse_expression(expression: str) -> tuple[str, set[str]]:
	parts = expression.split("-")
	if len(parts) != 2:
		raise Exception(f"Could not parse expression: {expression}")
	return parts[0], set(parts[1].split(","))


def manhattan_dist(a: tuple[int, int], b: tuple[int, int]) -> int:
	x1, y1 = a
	x2, y2 = b
	return abs(x1-x2) + abs(y1-y2)


if __name__ == "__main__":
	main()

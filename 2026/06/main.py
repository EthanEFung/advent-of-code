import sys
from collections import deque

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


def part_1(adj_list : AdjList, corners: list[str]) -> str:
	"""
	iterate over all nodes
		 get the shortest distances of the node to each corner
		 return if the distances are all the same
	raise an exception if we find non of the non-corners have
	equa-distance to the corners
	"""
	for node in adj_list:
		dist_to_corner = None
		is_middle = True
		for corner in corners:
			dist = shortest_dist(node, corner, adj_list)
			if dist_to_corner is None:
				dist_to_corner = dist
			elif dist_to_corner != dist:
				is_middle = False
				break
		if is_middle:
			return node
	raise Exception(f"could not determine middle\nadj_list: {adj_list}\ncorners:{corners}")


def parse_expression(expression: str) -> tuple[str, set[str]]:
	parts = expression.split("-")
	if len(parts) != 2:
		raise Exception(f"Could not parse expression: {expression}")
	return parts[0], set(parts[1].split(","))


def shortest_dist(src: str, dest: str, adj_list: dict[str, set[str]]) -> int:
	visited = set([src])
	queue = deque([(src, 0)])
	while len(queue) > 0:
		node, dist = queue.popleft()
		adjacencies = adj_list[node]
		if dest in adjacencies:
			return dist + 1
		for adj in adjacencies:
			if adj not in visited:
				visited.add(adj)
				queue.append((adj, dist + 1))
	raise Exception(f"could not determine shortest path from {src} to {dest}")


if __name__ == "__main__":
	main()

import sys

def main():
	if len(sys.argv) < 2:
		print("Please provide a filename as an argument.")
		exit(1)
		return

	input_path = sys.argv[1]
	
	instructions = ""
	with open(input_path, "r") as f:
		instructions = f.read().strip()

	print(f"part 1: {part_1(instructions)}")
	print(f"part 2: {part_2(instructions)}")


def part_1(instructions: str) -> int:
	"""
	we are trying to determine the distance a robot needs to travel

	the waypoints are the repeated sequence of 
	roygbv

	the robot will always start with r (red)

	we'll read the sequence and determine the distance it will take
	to travel to the next color

	what we know about part 1 is that we can utilize a sliding window
	that starts at the current index color finds the index of the next color
	we then add the difference to a total.

	"""
	total = 0
	span = "roygbvroygbv"
	waypoint = "r"
	for next in instructions:
		waypoint_index = span.find(waypoint)
		next_indices = [i for i, char in enumerate(span) if char == next]
		next_index = -1
		for i in next_indices:
			if i > waypoint_index:
				next_index = i
				break
		dist = next_index - waypoint_index
		total += dist
		waypoint = span[next_index]
		
	return total


def part_2(instructions: str) -> int:
	"""
	We are trying to have a robot travel the greatest distance in the infinitely
	repeating span of waypoints: "roygbv". We hope to do this by reordering
	a set of instructions that will force the robot to go to the furthest waypoint
	each time the robot arrives at one.

	if we start at waypoint "r", the best distance is to go to the next "r"
	which will be 6 waypoints away.
	otherwise "v" -> 5 
	otherwise "b" -> 4

	if we are starting at waypoint "v", the best distance is to go to the next
	"v" -> 6
	otherwise b -> 5
	otherwise g -> 4

	The underlying assumption is if we have repeated waypoints, then the best 
	course of action is to go to the same waypoint color if it's available. if
	not, then we'd find the next waypoint that is greatest distance.
	So if we receive the instructions:
	- rybryb

	We'd reorder the instructions into -> rrbbyy

	and starting from r means:

	  (dist to first r: 6)
	+ (dist to next r: 6)
	+ (dist to furthest waypoint from r -> b: 4)
	+ (dist to next b: 6)
	+ (dist to furthest waypoing from b -> y: 4)
	+ (dist to next y: 6)
	= 32

	---
	approach 1

	We can observe some fundamental attributes of this solution:
	1. for every count x of a waypoint, the greatest distance is 6 * (x - 1)
	2. for every distinct waypoint x is a furthest waypoint y

	We can break this problem further:

	answer 
	 = function(instructions)
	 = max_dist_between_same_waypoint(instructions)
	   + max_dist_between_diff_waypoints(instructions)

	Calculating max_dist_between_same_waypoint(instructions):

	we can store the counts of each character coming from the input

	so for example from instructions: 'rybryb'
	{
		"r": 2+1, // we're adding another 'r' since we should be starting there
		"y": 2,
		"b": 2,
	}
	
	Then take the dict counts and apply this formula: f(count) = 6 * (count - 1)
	{
		"r": 6 * (3 - 1),
		"y": 6 * (2 - 1),
		"b": 6 * (2 - 1)
	}
	=
	{
		"r": 12,
		"y": 6,
		"b": 6
	}
	=
	Then sum the sub_totals together
	24

	Calculating max_dist_between_diff_waypoints(instructions)

	given we know the available waypoints from counts dictionary
	"r" - "y" - "b"

	we'll find a sliding window that starts at the first occurence of waypoint
	x in this span:
	roygbvroygbv

	(algorithm starts at 'r' since we know we'll have at least 1)

	then create a sliding window that is just 6 characters in length
	(representing each waypoint), and walk the window backwards searching the
	remaining set of waypoints to determine the longest distance from the
	current waypoint

	in our example

	starting from 'r'
	create the window from the span: roygbv
	- has v? no
	- has b? yes
	(r to b) 4

	starting from 'b'
	create the window from the span: bvroyg 
	- has g? no
	- has y? yes
	(b to y) 4
	=
	There are no more neighbors to review so add the calculated distances
	8

	Therefore:
	answer
	= function(instructions)
	= max_distance_between_same_waypoints(instructions)
	  + max_distance_between_diff_waypoints(instructions)
	= 24 + 8
	= 32

	---
	approach 2
	we can sort the instructions and then walk through the distance algorithm
	we've implemented in part 1

	presummably easier to implement even if it would take more compute but at
	input the performance might be similar.

	"""
	# build a map of counts of each waypoint
	counts = {"r": 1}
	for waypoint in instructions:
		count = counts.get(waypoint, 0)
		counts[waypoint] = count + 1

	count_sum = 0
	for waypoint in counts:
		count_sum += counts[waypoint]

	num_waypoints = len(counts)

	# now we'll treat and manipulate the counts dictionary to act as a set of
	# available waypoints
	span = "roygbvroygbv"
	waypoint = "r"
	max_waypoint_dist = 0 # max distance between waypoints
	while waypoint in counts:
		counts.pop(waypoint)

		waypoint_index = span.find(waypoint)
		window = span[waypoint_index:waypoint_index + 6]

		# find farthest distance in counts
		for i in range(5, 0, -1):
			next = window[i]
			if next in counts:
				max_waypoint_dist += i # get the distance
				waypoint = next
				break

	return 6 * (count_sum - num_waypoints) + max_waypoint_dist


if __name__ == "__main__":
	main()

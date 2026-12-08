# This problem is a little different from normal grid BFS.

# The ball does not stop at every empty cell. Once it starts moving in a direction, it keeps rolling until it hits a wall.

# We only add the position where the ball stops to our queue.

from collections import deque

class Solution:
    def hasPath(self, maze: List[List[int]], start: List[int], destination: List[int]) -> bool:
        rows, cols = len(maze), len(maze[0])

        queue = deque([tuple(start)])
        visited = {tuple(start)}

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while queue:
            r, c = queue.popleft()

            # We only check the destination when the ball has stopped
            if [r, c] == destination:
                return True

            for dr, dc in directions:
                nr, nc = r, c

                # Keep rolling in this direction until we hit a wall
                while (0 <= nr + dr < rows and
                       0 <= nc + dc < cols and
                       maze[nr + dr][nc + dc] == 0):
                    nr += dr
                    nc += dc

                # Add the stopping position if we haven't visited it
                if (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc))

        return False

# Time Complexity: O(m * n * max(m, n)) - Each stopping position can roll in 4 directions.
# Space Complexity: O(m * n) - Queue and visited set can store up to m * n positions.
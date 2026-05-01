import sys

class Node():
    def __init__(self, state, parent, action):
        self.state = state
        self.parent = parent
        self.action = action


class StackFrontier():
    def __init__(self):
        self.frontier = []

    def add(self, node):
        self.frontier.append(node)

    def contains_state(self, state):
        return any(node.state == state for node in self.frontier)

    def empty(self):
        return len(self.frontier) == 0

    def remove(self):
        if self.empty():
            raise Exception("empty frontier")
        else:
            node = self.frontier[-1]
            self.frontier = self.frontier[:-1]
            return node


class QueueFrontier(StackFrontier):

    def remove(self):
        if self.empty():
            raise Exception("empty frontier")
        else:
            node = self.frontier[0]
            self.frontier = self.frontier[1:]
            return node


class PriorityQueueFrontier(StackFrontier):

    def add(self, node, priority=0):
        self.frontier.append((priority, node))
        self.frontier.sort(key=lambda x: x[0])

    def contains_state(self, state):
        return any(node.state == state for priority, node in self.frontier)

    def remove(self):
        if self.empty():
            raise Exception("empty frontier")
        else:
            priority, node = self.frontier[0]
            self.frontier = self.frontier[1:]
            return node

class Maze():

    def __init__(self, filename):

        # Read file and set height and width of maze
        with open(filename) as f:
            contents = f.read()

        # Validate start and goal
        if contents.count("A") != 1:
            raise Exception("maze must have exactly one start point")
        if contents.count("B") != 1:
            raise Exception("maze must have exactly one goal")

        # Determine height and width of maze
        contents = contents.splitlines()
        self.height = len(contents)
        self.width = max(len(line) for line in contents)

        # Keep track of walls
        self.walls = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                try:
                    if contents[i][j] == "A":
                        self.start = (i, j)
                        row.append(False)
                    elif contents[i][j] == "B":
                        self.goal = (i, j)
                        row.append(False)
                    elif contents[i][j] == " ":
                        row.append(False)
                    else:
                        row.append(True)
                except IndexError:
                    row.append(False)
            self.walls.append(row)

        self.solution = None


    def print(self):
        solution = self.solution[1] if self.solution is not None else None
        print()
        for i, row in enumerate(self.walls):
            for j, col in enumerate(row):
                if col:
                    print("█", end="")
                elif (i, j) == self.start:
                    print("A", end="")
                elif (i, j) == self.goal:
                    print("B", end="")
                elif solution is not None and (i, j) in solution:
                    print("*", end="")
                else:
                    print(" ", end="")
            print()
        print()


    def neighbors(self, state):
        row, col = state
        candidates = [
            ("up", (row - 1, col)),
            ("down", (row + 1, col)),
            ("left", (row, col - 1)),
            ("right", (row, col + 1))
        ]

        result = []
        for action, (r, c) in candidates:
            if 0 <= r < self.height and 0 <= c < self.width and not self.walls[r][c]:
                result.append((action, (r, c)))
        return result


    def heuristic(self, state):
        """Manhattan distancia"""
        row, col = state
        goal_row, goal_col = self.goal
        return abs(row - goal_row) + abs(col - goal_col)


    def solve(self):
        """Finds a solution using BFS (Breadth-First Search)."""

        # Keep track of number of states explored
        self.num_explored = 0

        # Initialize frontier to just the starting position
        start = Node(state=self.start, parent=None, action=None)
        frontier = QueueFrontier()
        frontier.add(start)
        # Initialize an empty explored set
        self.explored = set()

        # Keep looping until solution found
        while True:

            # If nothing left in frontier, then no path
            if frontier.empty():
                raise Exception("no solution")

            # Choose a node from the frontier
            node = frontier.remove()
            self.num_explored += 1

            # If node is the goal, then we have a solution
            if node.state == self.goal:
                actions = []
                cells = []
                while node.parent is not None:
                    actions.append(node.action)
                    cells.append(node.state)
                    node = node.parent
                actions.reverse()
                cells.reverse()
                self.solution = (actions, cells)
                return

            # Mark node as explored
            self.explored.add(node.state)

            # Add neighbors to frontier
            for action, state in self.neighbors(node.state):
                if not frontier.contains_state(state) and state not in self.explored:
                    child = Node(state=state, parent=node, action=action)
                    frontier.add(child)


    def solve_greedy(self):
        """Finds a solution using Greedy """

        # Keep track of number of states explored
        self.num_explored = 0

        # Initialize frontier to just the starting position
        start = Node(state=self.start, parent=None, action=None)
        frontier = PriorityQueueFrontier()
        frontier.add(start, priority=self.heuristic(self.start))

        # Initialize an empty explored set
        self.explored = set()

        # Keep looping until solution found
        while True:

            # If nothing left in frontier, then no path
            if frontier.empty():
                raise Exception("no solution")

            # Choose a node from the frontier (lowest heuristic value)
            node = frontier.remove()
            self.num_explored += 1

            # If node is the goal, then we have a solution
            if node.state == self.goal:
                actions = []
                cells = []
                while node.parent is not None:
                    actions.append(node.action)
                    cells.append(node.state)
                    node = node.parent
                actions.reverse()
                cells.reverse()
                self.solution = (actions, cells)
                return

            # Mark node as explored
            self.explored.add(node.state)

            # Add neighbors to frontier
            for action, state in self.neighbors(node.state):
                if not frontier.contains_state(state) and state not in self.explored:
                    child = Node(state=state, parent=node, action=action)
                    priority = self.heuristic(state)
                    frontier.add(child, priority=priority)


    def solve_astar(self):
        """Finds a solution using A* (f(n) = g(n) + h(n))."""

        # Keep track of number of states explored
        self.num_explored = 0

        # Initialize frontier to just the starting position
        start = Node(state=self.start, parent=None, action=None)
        frontier = PriorityQueueFrontier()
        frontier.add(start, priority=self.heuristic(self.start))

        # Initialize an empty explored set
        self.explored = set()

        # Keep track of g(n) - cost from start to each node
        g_values = {self.start: 0}

        # Keep looping until solution found
        while True:

            # If nothing left in frontier, then no path
            if frontier.empty():
                raise Exception("no solution")

            # Choose a node from the frontier (lowest f value)
            node = frontier.remove()
            self.num_explored += 1

            # If node is the goal, then we have a solution
            if node.state == self.goal:
                actions = []
                cells = []
                while node.parent is not None:
                    actions.append(node.action)
                    cells.append(node.state)
                    node = node.parent
                actions.reverse()
                cells.reverse()
                self.solution = (actions, cells)
                return

            # Mark node as explored
            self.explored.add(node.state)

            # Add neighbors to frontier
            for action, state in self.neighbors(node.state):
                if state not in self.explored:
                    # Calculate g(n) for this neighbor
                    new_g = g_values[node.state] + 1

                    # If we found a better path or this is a new state
                    if state not in g_values or new_g < g_values[state]:
                        g_values[state] = new_g
                        h = self.heuristic(state)
                        f = new_g + h
                        child = Node(state=state, parent=node, action=action)
                        frontier.add(child, priority=f)


    def output_image(self, filename, show_solution=True, show_explored=False, show_distances=False):
        from PIL import Image, ImageDraw, ImageFont
        cell_size = 50
        cell_border = 2

        # Create a blank canvas
        img = Image.new(
            "RGBA",
            (self.width * cell_size, self.height * cell_size),
            "black"
        )
        draw = ImageDraw.Draw(img)
        font = ImageFont.load_default()

        solution = self.solution[1] if self.solution is not None else None
        for i, row in enumerate(self.walls):
            for j, col in enumerate(row):

                # Walls
                if col:
                    fill = (40, 40, 40)

                # Start
                elif (i, j) == self.start:
                    fill = (255, 0, 0)

                # Goal
                elif (i, j) == self.goal:
                    fill = (0, 171, 28)

                # Solution
                elif solution is not None and show_solution and (i, j) in solution:
                    fill = (220, 235, 113)

                # Explored
                elif solution is not None and show_explored and (i, j) in self.explored:
                    fill = (212, 97, 85)

                # Empty cell
                else:
                    fill = (237, 240, 252)

                # Draw cell
                x0 = j * cell_size + cell_border
                y0 = i * cell_size + cell_border
                x1 = (j + 1) * cell_size - cell_border
                y1 = (i + 1) * cell_size - cell_border
                draw.rectangle([(x0, y0), (x1, y1)], fill=fill)

                # Draw Manhattan distance number for non-wall cells
                if not col and show_distances:
                    distance = str(self.heuristic((i, j)))
                    bbox = draw.textbbox((0, 0), distance, font=font)
                    text_width = bbox[2] - bbox[0]
                    text_height = bbox[3] - bbox[1]
                    text_x = x0 + (cell_size - 2 * cell_border - text_width) / 2
                    text_y = y0 + (cell_size - 2 * cell_border - text_height) / 2
                    text_color = (0, 0, 0) if fill[0] + fill[1] + fill[2] > 400 else (255, 255, 255)
                    draw.text((text_x, text_y), distance, fill=text_color, font=font)

                # Draw A/B labels if needed
                if not col and (i, j) == self.start:
                    draw.text((x0 + 5, y0 + 5), "A", fill=(255, 255, 255), font=font)
                elif not col and (i, j) == self.goal:
                    draw.text((x0 + 5, y0 + 5), "B", fill=(255, 255, 255), font=font)

        img.save(filename)


if len(sys.argv) != 2:
    sys.exit("Usa: python Laberinto.py maze.txt")

m = Maze(sys.argv[1])
print("Maze:")
m.print()

# Solve using BFS
print("=" * 50)
print("POR BFS")
print("=" * 50)
m.solve()
print("Estados Explorados:", m.num_explored)
print("Solucion:")
m.print()
m.output_image("maze_bfs.png", show_explored=True, show_distances=False)


# Solve using Greedy
print("=" * 50)
print(" GREEDY ")
print("=" * 50)
m2 = Maze(sys.argv[1])
m2.solve_greedy()
print("Estados Explorados:", m2.num_explored)
print("Solucion:")
m2.print()
m2.output_image("por_greedy.png", show_explored=True, show_distances=True)


# Solve using A*
print("=" * 50)
print("POR A* ")
print("=" * 50)
m3 = Maze(sys.argv[1])
m3.solve_astar()
print("Estados Explorados:", m3.num_explored)
print("Solucion:")
m3.print()
m3.output_image("por_a.png", show_explored=True, show_distances=True)


print("=" * 50)
print("RESUMEN")
print("=" * 50)
print(f"BFS    - Estados Explorados: {m.num_explored}")
print(f"Greedy - Estados Explorados: {m2.num_explored}")
print(f"A*     - Estados Explorados: {m3.num_explored}")


"""64-Maze Blitz entry: fastest shortest-path answers for a batch of mazes.

Reads the single batch file in /input (<id>.in), writes one answer per
maze to /output/<id>.out: the fewest 4-directional steps from 'S' to
'E', or -1 when 'E' cannot be reached. Standard input and output are
not used.

Method: bidirectional breadth-first search. Each maze is laid out flat
in a bytearray padded with a wall border, so neighbour arithmetic is
plain integer offsets with no bounds checks. One signed distance list
serves both searches: a positive entry d + 1 means the cell is d steps
from 'S', a negative entry -(d + 1) means d steps from 'E', and 0
means unvisited. Whichever frontier is smaller expands by one layer;
stepping onto a cell the other search has claimed yields a complete
path length, and the search stops once the two frontier depths can no
longer beat the best length found. Expanding the smaller side keeps
open grids cheap and lets a walled-off pocket exhaust itself instead
of flooding the whole maze.
"""

import os

IN_DIR = "/input"
OUT_DIR = "/output"

WALL = 35   # '#'
START = 83  # 'S'
EXIT = 69   # 'E'
UNREACHED = 1 << 30


def shortest_path(rows, cols, grid_lines):
    """Fewest steps from S to E in one maze, or -1 if unreachable."""
    width = cols + 2
    grid = bytearray(b"#" * (width * (rows + 2)))
    pos = width + 1
    for line in grid_lines:
        grid[pos:pos + cols] = line[:cols]
        pos += width

    start = grid.find(START)
    target = grid.find(EXIT)
    dist = [0] * len(grid)
    dist[start] = 1
    dist[target] = -1
    from_start = [start]
    from_exit = [target]
    depth_start = 0
    depth_exit = 0
    best = UNREACHED

    # Stop once the frontier depths can no longer beat the best meeting.
    while from_start and from_exit:
        if depth_start + depth_exit + 1 >= best:
            break
        if len(from_start) <= len(from_exit):
            nxt = []
            append = nxt.append
            mark = depth_start + 2
            for cell in from_start:
                nb = cell - 1
                if grid[nb] != WALL:
                    seen = dist[nb]
                    if seen == 0:
                        dist[nb] = mark
                        append(nb)
                    elif seen < 0:
                        cand = depth_start - seen
                        if cand < best:
                            best = cand
                nb = cell + 1
                if grid[nb] != WALL:
                    seen = dist[nb]
                    if seen == 0:
                        dist[nb] = mark
                        append(nb)
                    elif seen < 0:
                        cand = depth_start - seen
                        if cand < best:
                            best = cand
                nb = cell - width
                if grid[nb] != WALL:
                    seen = dist[nb]
                    if seen == 0:
                        dist[nb] = mark
                        append(nb)
                    elif seen < 0:
                        cand = depth_start - seen
                        if cand < best:
                            best = cand
                nb = cell + width
                if grid[nb] != WALL:
                    seen = dist[nb]
                    if seen == 0:
                        dist[nb] = mark
                        append(nb)
                    elif seen < 0:
                        cand = depth_start - seen
                        if cand < best:
                            best = cand
            from_start = nxt
            depth_start += 1
        else:
            nxt = []
            append = nxt.append
            mark = -(depth_exit + 2)
            for cell in from_exit:
                nb = cell - 1
                if grid[nb] != WALL:
                    seen = dist[nb]
                    if seen == 0:
                        dist[nb] = mark
                        append(nb)
                    elif seen > 0:
                        cand = depth_exit + seen
                        if cand < best:
                            best = cand
                nb = cell + 1
                if grid[nb] != WALL:
                    seen = dist[nb]
                    if seen == 0:
                        dist[nb] = mark
                        append(nb)
                    elif seen > 0:
                        cand = depth_exit + seen
                        if cand < best:
                            best = cand
                nb = cell - width
                if grid[nb] != WALL:
                    seen = dist[nb]
                    if seen == 0:
                        dist[nb] = mark
                        append(nb)
                    elif seen > 0:
                        cand = depth_exit + seen
                        if cand < best:
                            best = cand
                nb = cell + width
                if grid[nb] != WALL:
                    seen = dist[nb]
                    if seen == 0:
                        dist[nb] = mark
                        append(nb)
                    elif seen > 0:
                        cand = depth_exit + seen
                        if cand < best:
                            best = cand
            from_exit = nxt
            depth_exit += 1

    return best if best != UNREACHED else -1


def solve_batch(data):
    """Answer bytes for one whole input file."""
    lines = data.split(b"\n")
    count = int(lines[0])
    idx = 1
    answers = []
    for _ in range(count):
        head = lines[idx].split()
        idx += 1
        rows = int(head[0])
        cols = int(head[1])
        answers.append(str(shortest_path(rows, cols, lines[idx:idx + rows])))
        idx += rows
    return ("\n".join(answers) + "\n").encode()


def main():
    name = next(n for n in os.listdir(IN_DIR) if n.endswith(".in"))
    with open(os.path.join(IN_DIR, name), "rb") as fh:
        data = fh.read()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, name[:-3] + ".out"), "wb") as fh:
        fh.write(solve_batch(data))


if __name__ == "__main__":
    main()

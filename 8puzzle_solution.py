import heapq


def manhattan(state):
    distance = 0
    for idx, val in enumerate(state):
        if val != 0:
            target_r, target_c = divmod(val - 1, 3)
            curr_r, curr_c = divmod(idx, 3)
            distance += abs(target_r - curr_r) + abs(target_c - curr_c)
    return distance


def solve_8_puzzle(start):
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    pq = [(manhattan(start), 0, start, [])]
    visited = set()

    while pq:
        _, g, state, path = heapq.heappop(pq)
        if state == goal:
            return path + [state]
        if state in visited:
            continue
        visited.add(state)

        zero = state.index(0)
        r, c = divmod(zero, 3)
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 3 and 0 <= nc < 3:
                nz = nr * 3 + nc
                nxt = list(state)
                nxt[zero], nxt[nz] = nxt[nz], nxt[zero]
                nxt_tuple = tuple(nxt)
                if nxt_tuple not in visited:
                    heapq.heappush(
                        pq,
                        (
                            g + 1 + manhattan(nxt_tuple),
                            g + 1,
                            nxt_tuple,
                            path + [state],
                        ),
                    )
    return None


start_state = (1, 2, 3, 4, 0, 6, 7, 5, 8)
solution = solve_8_puzzle(start_state)
for step in solution:
    print(step[:3], "\n", step[3:6], "\n", step[6:], "\n---")

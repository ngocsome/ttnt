from collections import deque

def reconstruct_path(father, start, goal):
    if goal != start and goal not in father:
        return None

    path = []
    cur = goal
    while cur != start:
        path.append(cur)
        cur = father[cur]
    path.append(start)
    path.reverse()
    return path


def bfs(maze, start, goal):
    rows, cols = len(maze), len(maze[0])

    MO = deque()     # danh sách đang xét (queue - FIFO)
    DONG = set()     # danh sách đã xét
    father = {}      # father[v] = n để truy vết đường đi

    # MO = MO ∪ {T0}
    MO.append(start)

    # để tránh đưa trùng vào MO
    in_MO = {start}

    while MO:  # while (MO != ∅)
        n = MO.popleft()     # n = get(MO) (FIFO)
        in_MO.discard(n)

        if n == goal:
            return reconstruct_path(father, start, goal)

        DONG.add(n)          # DONG = DONG ∪ {n}

        x, y = n
        # for các đỉnh kề v của n
        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            nx, ny = x + dx, y + dy
            v = (nx, ny)

            if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny] == 0:
                # v chưa được xét (chưa ở trong DONG)
                if v not in DONG and v not in in_MO:
                    MO.append(v)        # thêm vào cuối MO (queue)
                    in_MO.add(v)
                    father[v] = n       # father(v) = n

    return None



def reconstruct_path(father, start, goal):
    # Truy vết đường đi từ goal về start dựa trên father
    if goal != start and goal not in father:
        return None

    path = []
    cur = goal
    while cur != start:
        path.append(cur)
        cur = father[cur]
    path.append(start)
    path.reverse()
    return path


def dfs(maze, start, goal):
    rows, cols = len(maze), len(maze[0])

    MO = []          # danh sách đang xét (stack - LIFO)
    DONG = set()     # danh sách đã xét (closed list)
    father = {}      # lưu cha để truy vết đường đi: father[v] = n

    # MO = MO ∪ {T0}
    MO.append(start)

    # để tránh đưa 1 đỉnh vào MO nhiều lần (không bắt buộc trong mã giả, nhưng nên có)
    in_MO = {start}

    while MO:  # while (MO != ∅)
        n = MO.pop()        # n = get(MO) (LIFO)
        in_MO.discard(n)

        if n == goal:       # nếu n là trạng thái kết thúc
            return reconstruct_path(father, start, goal)

        DONG.add(n)         # DONG = DONG ∪ {n}

        x, y = n
        # for các đỉnh kề v của n
        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            nx, ny = x + dx, y + dy
            v = (nx, ny)

            # kiểm tra hợp lệ + đi được
            if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny] == 0:
                # if (v chưa được xét) => v chưa ở trong DONG
                if v not in DONG and v not in in_MO:
                    MO.append(v)        # MO = MO ∪ {v} (đưa vào đầu DS MO => stack)
                    in_MO.add(v)
                    father[v] = n       # father(v) = n

    return None





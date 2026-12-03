
from collections import deque

from game.board import get_neighbors


# =========================================================
# 1. TÍNH KHOẢNG CÁCH NGẮN NHẤT BẰNG BFS
# =========================================================

def maze_distance(board, start, goal):
    """
    Tính khoảng cách ngắn nhất giữa hai ô,
    có tính đến các bức tường trên bản đồ.
    """

    if start == goal:
        return 0

    queue = deque([(start, 0)])
    visited = {start}

    while queue:

        current, distance = queue.popleft()

        for neighbor in get_neighbors(board, current):

            if neighbor in visited:
                continue

            if neighbor == goal:
                return distance + 1

            visited.add(neighbor)
            queue.append((neighbor, distance + 1))

    return float("inf")


# =========================================================
# 2. ĐẾM SỐ THỨC ĂN TRONG KHU VỰC CÓ THỂ TIẾP CẬN
# =========================================================

def count_nearby_foods(board, pacman, foods, max_distance=4):
    """
    Đếm số thức ăn có thể tiếp cận trong bán kính khoảng cách BFS.

    Mục đích: khuyến khích Pac-Man tiến vào khu vực
    có nhiều thức ăn.
    """

    if not foods:
        return 0

    queue = deque([(pacman, 0)])
    visited = {pacman}
    count = 0

    while queue:

        current, distance = queue.popleft()

        if current in foods:
            count += 1

        if distance >= max_distance:
            continue

        for neighbor in get_neighbors(board, current):

            if neighbor not in visited:

                visited.add(neighbor)

                queue.append((
                    neighbor,
                    distance + 1
                ))

    return count


# =========================================================
# 3. HÀM ĐÁNH GIÁ TRẠNG THÁI
# =========================================================

def evaluate_state(
    board,
    pacman,
    ghosts,
    foods,
    powerup_pos=None,
    powerup_active=False
):
    """
    Đánh giá trạng thái từ góc nhìn Pac-Man.

    Điểm cao: có lợi cho Pac-Man.
    Điểm thấp: có lợi cho Ghost.
    """

    score = 0.0

    # -----------------------------------------------------
    # 1. Khoảng cách đến thức ăn gần nhất
    # -----------------------------------------------------

    if foods:

        food_distances = [
            maze_distance(board, pacman, food)
            for food in foods
        ]

        reachable_distances = [
            distance
            for distance in food_distances
            if distance != float("inf")
        ]

        if reachable_distances:

            nearest_food = min(reachable_distances)

            # Thưởng khi gần thức ăn.
            score -= 3.0 * nearest_food

    # -----------------------------------------------------
    # 2. Số lượng thức ăn còn lại
    # -----------------------------------------------------

    score -= 5.0 * len(foods)

    # -----------------------------------------------------
    # 3. Khu vực có nhiều thức ăn
    # -----------------------------------------------------

    nearby_food_count = count_nearby_foods(
        board,
        pacman,
        foods,
        max_distance=4
    )

    score += 2.0 * nearby_food_count

    # -----------------------------------------------------
    # 4. Mức độ nguy hiểm từ Ghost
    # -----------------------------------------------------

    if ghosts:

        ghost_distances = [
            maze_distance(board, pacman, ghost)
            for ghost in ghosts
        ]

        reachable_ghost_distances = [
            distance
            for distance in ghost_distances
            if distance != float("inf")
        ]

        if reachable_ghost_distances:

            nearest_ghost = min(reachable_ghost_distances)

            if powerup_active:

                # Khi có Power-up, Ghost ít nguy hiểm hơn.
                threat = max(0, 5 - nearest_ghost)

                score -= 3.0 * threat

            else:

                # Khi không có Power-up, cần tránh Ghost.
                threat = max(0, 6 - nearest_ghost)

                score -= 15.0 * threat

    # -----------------------------------------------------
    # 5. Power-up
    # -----------------------------------------------------

    if powerup_active:

        score += 30.0

    elif powerup_pos is not None:

        powerup_distance = maze_distance(
            board,
            pacman,
            powerup_pos
        )

        if powerup_distance != float("inf"):

            score += max(
                0,
                8 - powerup_distance
            ) * 2.5

    return score

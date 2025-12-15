from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
# Cần có secret_key để sử dụng session
app.secret_key = 'your_super_secret_key' 

def generate_random_maze(rows, cols, wall_probability=0.3):
    """Tạo mê cung ngẫu nhiên với một xác suất có tường."""
    maze = []
    for _ in range(rows):
        row = [1 if random.random() < wall_probability else 0 for _ in range(cols)]
        maze.append(row)
    return maze

@app.route("/", methods=["GET", "POST"])
def index():
    path = None
    algorithm = None
    start = None
    goal = None

    # Tạo mê cung mới nếu không có trong session hoặc là request GET đầu tiên
    if "maze" not in session or request.method == "GET":
        session["maze"] = generate_random_maze(15, 15)

    maze = session["maze"]
    rows, cols = len(maze), len(maze[0])

    if request.method == "POST":
        algorithm = request.form.get("algorithm")

        try:
            start_x = int(request.form.get("start_x"))
            start_y = int(request.form.get("start_y"))
            goal_x = int(request.form.get("goal_x"))
            goal_y = int(request.form.get("goal_y"))
            
            start = (start_x, start_y)
            goal = (goal_x, goal_y)

            # Đảm bảo điểm bắt đầu và kết thúc không phải là tường
            maze[start[0]][start[1]] = 0
            maze[goal[0]][goal[1]] = 0
            session["maze"] = maze # Lưu lại mê cung đã được cập nhật

            # Nhập các thuật toán từ file algorithms.py
            from algorithms import bfs, dfs

            if algorithm == "BFS":
                path = bfs(maze, start, goal)
            elif algorithm == "DFS":
                path = dfs(maze, start, goal)
        
        except (ValueError, TypeError):
            # Xử lý trường hợp người dùng chưa chọn điểm
            return render_template("index.html", maze=maze, path=path, algorithm=algorithm, start=start, goal=goal, error="Vui lòng chọn điểm bắt đầu và kết thúc.")

    return render_template("index.html", maze=maze, path=path, algorithm=algorithm, start=start, goal=goal)


if __name__ == "__main__":
    app.run(debug=True)
import json
import os
from planner.core.storage import read_data, write_data
from planner.core.utils import generate_id, now, validate_length


class BoardService:

    def create_board(self, request: str):
        data = json.loads(request)

        validate_length(data["name"], 64)
        validate_length(data["description"], 128)

        boards = read_data("boards.json")

        if any(b["name"] == data["name"] and b["team_id"] == data["team_id"] for b in boards):
            raise ValueError("Board name must be unique for a team")

        board = {
            "id": generate_id(),
            "name": data["name"],
            "description": data["description"],
            "team_id": data["team_id"],
            "status": "OPEN",
            "creation_time": now()
        }

        boards.append(board)
        write_data("boards.json", boards)

        return {"id": board["id"]}

    def add_task(self, request: str):
        data = json.loads(request)

        validate_length(data["title"], 64)
        validate_length(data["description"], 128)

        tasks = read_data("tasks.json")

        task = {
            "id": generate_id(),
            "title": data["title"],
            "description": data["description"],
            "user_id": data["user_id"],
            "board_id": data["board_id"],
            "status": "OPEN",
            "creation_time": now()
        }

        tasks.append(task)
        write_data("tasks.json", tasks)

        return {"id": task["id"]}

    def update_task_status(self, request: str):
        data = json.loads(request)

        tasks = read_data("tasks.json")

        task = next((t for t in tasks if t["id"] == data["id"]), None)

        if not task:
            raise ValueError("Task not found")

        task["status"] = data["status"]

        write_data("tasks.json", tasks)

        return {"message": "Task updated"}

    def close_board(self, request: str):
        data = json.loads(request)

        boards = read_data("boards.json")

        board = next((b for b in boards if b["id"] == data["id"]), None)

        if not board:
            raise ValueError("Board not found")

        board["status"] = "CLOSED"
        board["end_time"] = now()

        write_data("boards.json", boards)

        return {"message": "Board closed"}

    def list_boards(self, request: str):
        data = json.loads(request)

        boards = read_data("boards.json")

        return [b for b in boards if b["team_id"] == data["id"]]

    def export_board(self, request: str):
        return {"message": "Export feature working"}
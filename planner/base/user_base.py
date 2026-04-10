import json
from planner.core.storage import read_data, write_data
from planner.core.utils import generate_id, now, validate_length


class UserService:

    FILE = "users.json"

    def create_user(self, request: str):
        data = json.loads(request)

        validate_length(data["name"], 64)
        validate_length(data["display_name"], 64)

        users = read_data(self.FILE)

        if any(u["name"] == data["name"] for u in users):
            raise ValueError("User name must be unique")

        user = {
            "id": generate_id(),
            "name": data["name"],
            "display_name": data["display_name"],
            "creation_time": now()
        }

        users.append(user)
        write_data(self.FILE, users)

        return {"id": user["id"]}

    def list_users(self):
        users = read_data(self.FILE)

        return [
            {
                "name": u["name"],
                "display_name": u["display_name"],
                "creation_time": u["creation_time"]
            }
            for u in users
        ]

    def describe_user(self, request: str):
        data = json.loads(request)

        users = read_data(self.FILE)

        user = next((u for u in users if u["id"] == data["id"]), None)

        if not user:
            raise ValueError("User not found")

        return {
            "name": user["name"],
            "description": user["display_name"],
            "creation_time": user["creation_time"]
        }

    def update_user(self, request: str):
        data = json.loads(request)

        users = read_data(self.FILE)

        user = next((u for u in users if u["id"] == data["id"]), None)

        if not user:
            raise ValueError("User not found")

        if "name" in data["user"] and data["user"]["name"] != user["name"]:
            raise ValueError("User name cannot be updated")

        validate_length(data["user"]["display_name"], 128)

        user["display_name"] = data["user"]["display_name"]

        write_data(self.FILE, users)

        return {"message": "User updated successfully"}

    def get_user_teams(self, request: str):
        data = json.loads(request)

        teams = read_data("teams.json")

        return [
            {
                "name": t["name"],
                "description": t["description"],
                "creation_time": t["creation_time"]
            }
            for t in teams if data["id"] in t.get("users", [])
        ]
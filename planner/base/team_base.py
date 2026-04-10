import json
from planner.core.storage import read_data, write_data
from planner.core.utils import generate_id, now, validate_length


class TeamService:

    FILE = "teams.json"

    def create_team(self, request: str):
        data = json.loads(request)

        validate_length(data["name"], 64)
        validate_length(data["description"], 128)

        teams = read_data(self.FILE)

        if any(t["name"] == data["name"] for t in teams):
            raise ValueError("Team name must be unique")

        team = {
            "id": generate_id(),
            "name": data["name"],
            "description": data["description"],
            "admin": data["admin"],
            "users": [data["admin"]],
            "creation_time": now()
        }

        teams.append(team)
        write_data(self.FILE, teams)

        return {"id": team["id"]}

    def list_teams(self):
        return read_data(self.FILE)

    def describe_team(self, request: str):
        data = json.loads(request)

        teams = read_data(self.FILE)

        team = next((t for t in teams if t["id"] == data["id"]), None)

        if not team:
            raise ValueError("Team not found")

        return {
            "name": team["name"],
            "description": team["description"],
            "creation_time": team["creation_time"],
            "admin": team["admin"]
        }

    def update_team(self, request: str):
        data = json.loads(request)

        teams = read_data(self.FILE)

        team = next((t for t in teams if t["id"] == data["id"]), None)

        if not team:
            raise ValueError("Team not found")

        validate_length(data["team"]["name"], 64)
        validate_length(data["team"]["description"], 128)

        team["name"] = data["team"]["name"]
        team["description"] = data["team"]["description"]
        team["admin"] = data["team"]["admin"]

        write_data(self.FILE, teams)

        return {"message": "Team updated successfully"}

    def add_users_to_team(self, request: str):
        data = json.loads(request)

        teams = read_data(self.FILE)

        team = next((t for t in teams if t["id"] == data["id"]), None)

        if not team:
            raise ValueError("Team not found")

        team["users"] = list(set(team.get("users", []) + data["users"]))

        write_data(self.FILE, teams)

        return {"message": "Users added successfully"}

    def remove_users_from_team(self, request: str):
        data = json.loads(request)

        teams = read_data(self.FILE)

        team = next((t for t in teams if t["id"] == data["id"]), None)

        if not team:
            raise ValueError("Team not found")

        team["users"] = [u for u in team["users"] if u not in data["users"]]

        write_data(self.FILE, teams)

        return {"message": "Users removed successfully"}

    def list_team_users(self, request: str):
        data = json.loads(request)

        teams = read_data(self.FILE)
        users = read_data("users.json")

        team = next((t for t in teams if t["id"] == data["id"]), None)

        if not team:
            raise ValueError("Team not found")

        return [
            u for u in users if u["id"] in team.get("users", [])
        ]
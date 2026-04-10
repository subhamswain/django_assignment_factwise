from django.http import JsonResponse
from planner.base.user_base import UserService
from planner.base.team_base import TeamService
from planner.base.project_board_base import BoardService

user_service = UserService()
team_service = TeamService()
board_service = BoardService()


def handle_request(func, request, is_list=False):
    try:
        body = request.body.decode()

        if body:
            result = func(body)
        else:
            result = func()

        return JsonResponse(result, safe=is_list)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


# ================= USER =================

def create_user(request):
    return handle_request(user_service.create_user, request)

def list_users(request):
    return JsonResponse(user_service.list_users(), safe=False)

def describe_user(request):
    return handle_request(user_service.describe_user, request)

def update_user(request):
    return handle_request(user_service.update_user, request)

def get_user_teams(request):
    return JsonResponse(user_service.get_user_teams(request.body.decode()), safe=False)


# ================= TEAM =================

def create_team(request):
    return handle_request(team_service.create_team, request)

def list_teams(request):
    return JsonResponse(team_service.list_teams(), safe=False)

def describe_team(request):
    return handle_request(team_service.describe_team, request)

def update_team(request):
    return handle_request(team_service.update_team, request)

def add_users_to_team(request):
    return handle_request(team_service.add_users_to_team, request)

def remove_users_from_team(request):
    return handle_request(team_service.remove_users_from_team, request)

def list_team_users(request):
    return JsonResponse(team_service.list_team_users(request.body.decode()), safe=False)


# ================= BOARD =================

def create_board(request):
    return handle_request(board_service.create_board, request)

def add_task(request):
    return handle_request(board_service.add_task, request)

def update_task_status(request):
    return handle_request(board_service.update_task_status, request)

def close_board(request):
    return handle_request(board_service.close_board, request)

def list_boards(request):
    return JsonResponse(board_service.list_boards(request.body.decode()), safe=False)

def export_board(request):
    return handle_request(board_service.export_board, request)
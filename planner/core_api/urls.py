from django.urls import path
from . import views

urlpatterns = [
    # USER
    path('create_user', views.create_user),
    path('list_users', views.list_users),
    path('describe_user', views.describe_user),
    path('update_user', views.update_user),
    path('get_user_teams', views.get_user_teams),

    # TEAM
    path('create_team', views.create_team),
    path('list_teams', views.list_teams),
    path('describe_team', views.describe_team),
    path('update_team', views.update_team),
    path('add_users_to_team', views.add_users_to_team),
    path('remove_users_from_team', views.remove_users_from_team),
    path('list_team_users', views.list_team_users),

    # BOARD
    path('create_board', views.create_board),
    path('add_task', views.add_task),
    path('update_task_status', views.update_task_status),
    path('close_board', views.close_board),
    path('list_boards', views.list_boards),
    path('export_board', views.export_board),
]
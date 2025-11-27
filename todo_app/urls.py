# urls
from django.urls import path
from . import views
from django.contrib.auth.views import LoginView  # ✅ import from django
from django.contrib.auth.views import LogoutView  # ✅ import from Django
from .views import RegisterView

app_name = 'todo_app'


urlpatterns = [
path('', views.IndexView.as_view(), name='index'),
path('todo/add/', views.TodoCreateView.as_view(), name='todo_add'),
path('todo/<int:pk>/edit/', views.TodoUpdateView.as_view(), name='todo_edit'),
path('todo/<int:pk>/delete/', views.TodoDeleteView.as_view(), name='todo_delete'),
path('accounts/login/', LoginView.as_view(template_name='todo_app/login.html'), name='login'),
path('accounts/logout/', LogoutView.as_view(next_page='login'), name='logout'),
path('accounts/register/', RegisterView.as_view(), name='register'),
]
# views
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.views import LoginView as DjangoLoginView, LogoutView as DjangoLogoutView
from django.urls import reverse_lazy
from django.views import generic
from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Todo
from .forms import TodoForm
from django.views.generic import DeleteView

from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.views import View

class RegisterView(View):
    template_name = 'todo_app/register.html'

    def get(self, request):
        form = UserCreationForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  # redirect after successful registration
        return render(request, self.template_name, {'form': form})
    

class IndexView(LoginRequiredMixin, generic.ListView):
    model = Todo
    template_name = 'todo_app/index.html'
    context_object_name = 'todos'


def get_queryset(self):
    return Todo.objects.filter(owner=self.request.user)


class TodoCreateView(LoginRequiredMixin, generic.CreateView):
    model = Todo
    form_class = TodoForm
    template_name = 'todo_app/todo_form.html'
    success_url = reverse_lazy('todo_app:index')


def form_valid(self, form):
    form.instance.owner = self.request.user
    return super().form_valid(form)


class TodoUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Todo
    form_class = TodoForm

class TodoDeleteView(DeleteView):
    model = Todo
    template_name = 'todo_app/todo_confirm_delete.html'
    success_url = reverse_lazy('todo-list')
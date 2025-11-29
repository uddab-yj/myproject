from django.http import HttpRequest
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from .models import Item

# Create your views here.


def signin_view(request: HttpRequest):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            User.objects.create_user(username=username, password=password)
        except ImportError as e:
            return render(request, 'sign-in.html', {'error': f"Error creating user: {e}"})
    return render(request, 'sign-in.html', {'some': 'data'})


def signup_view(request: HttpRequest):
    request.user.get_username()  # Accessing request.user for potential future use

    return render(request, 'sign-up.html', {'some': 'data'})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # User is authenticated
            login(request, user)
            return redirect('list')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html', {'some': 'data'})


class Item(CreateView):
    model = Item
    fields = ['title', 'description', 'image', 'reactions', 'created_user']
    template_name = 'item_form.html'
    success_url = reverse_lazy('item_list')

    def form_valid(self, form):
        form.instance.created_user = self.request.user
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['some'] = 'data'
        return context
    
def item_list_view(request: HttpRequest):
    items = Item.objects.all()
    return render(request, 'item_list.html', {'items': items, 'some': 'data'})
def item_detail_view(request: HttpRequest, item_id: int):
    item = Item.objects.get(id=item_id)
    return render(request, 'item_detail.html', {'item': item, 'some': 'data'})

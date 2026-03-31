from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import logindata, userdata, BlogForm
from .models import Blog


# Home page
def index(request):
    return render(request, "index.html")

@login_required(login_url="login_page")
def users_home(request):
    return render(request, "user/user_home.html")
def user_register(request):
    login_form = logindata()
    user_form = userdata()
    if request.method == "POST":
        login_form = logindata(request.POST)
        user_form = userdata(request.POST)

        if login_form.is_valid() and user_form.is_valid():
            user = login_form.save(commit=False)
            user.is_user = True
            user.save()

            profile = user_form.save(commit=False)
            profile.user = user
            profile.save()

            messages.success(request, "Account created successfully!")
            return redirect("login_page")

        messages.error(request, "Please fix the errors!")

    return render(request, "user/user_reg.html", {"login": login_form,"users": user_form})


def login_page(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("users_home")

        messages.error(request, "Invalid username or password")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("login_page")


@login_required(login_url="login_page")
def blog_list(request):
    blogs = Blog.objects.all()
    return render(request, "blog/blog_list.html", {"blogs": blogs})


@login_required(login_url="login_page")
def blog_detail(request, pk):
    blog = Blog.objects.get(pk=pk)
    return render(request, "blog/blog_detail.html", {"blog": blog})


@login_required(login_url="login_page")
def blog_add(request):
    form = BlogForm()
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.author = request.user
            blog.save()
            messages.success(request, "Blog added successfully!")
            return redirect("blog_list")
    return render(request, "blog/blog_add.html", {"form": form})
@login_required(login_url="login_page")
def blog_edit(request, pk):
    blog = Blog.objects.get(pk=pk)
    if blog.author != request.user:
        messages.error(request, "You can only edit your own blogs!")
        return redirect("blog_list")
    form = BlogForm(instance=blog)
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES, instance=blog)
        if form.is_valid():
            form.save()
            messages.success(request, "Blog updated successfully!")
            return redirect("blog_list")

    return render(request, "blog/blog_edit.html", {"form": form})


@login_required(login_url="login_page")
def blog_delete(request, pk):
    blog = Blog.objects.get(pk=pk)
    if blog.author != request.user:
        messages.error(request, "You can only delete your own blogs!")
        return redirect("blog_list")

    if request.method == "POST":
        blog.delete()
        messages.success(request, "Blog deleted successfully!")
        return redirect("blog_list")

    return render(request, "blog/blog_delete.html", {"blog": blog})

def dashboard(request):
    return render(request, "dashboard.html")
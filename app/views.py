from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404

from .models import Blog
from .forms import BlogForm
from django.contrib import messages
from .forms import SignupForm,ContactForm
from .models import Comment





from django.contrib.auth import authenticate, login as login_auth,update_session_auth_hash,logout
from django.contrib.auth.decorators import login_required


def index(request):
    if request.method == "POST":
        if request.user.is_authenticated:
            blog_id = request.POST.get("blog_id")
            text = request.POST.get("text")

            Comment.objects.create(
                blog_id=blog_id,
                user=request.user,
                text=text
            )
            return redirect("index")
        else:
            return redirect("login_user")

    data = Blog.objects.all().order_by('-id')
    comments = Comment.objects.all()

    return render(request, 'index.html', {
        "datas": data,
        "comments": comments
    })

def photography(request):
    # Get all blog posts that have an image
    data = Blog.objects.exclude(image='').order_by('-id')  # newest first
    return render(request, 'photography.html', {"datas": data})

def travel(request):
    return render(request, 'travel.html')

def fashion(request):
    return render(request, 'fashion.html')
def about(request):
    return render(request, 'about.html')
def contact(request):
    return render(request, 'contact.html')

@login_required(login_url='/login/')
def create(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)  # Stop saving yet
            blog.user = request.user        # Assign logged-in user
            blog.save()                     # Save to database
            return redirect("index")
    else:
        form = BlogForm()

    return render(request, "create_post.html", {"form": form})

@login_required
def edit_blog(request, id):
    blog = get_object_or_404(Blog, id=id)
    # Only allow owner (or admin) to edit
    if request.user != blog.user and not request.user.is_superuser:
        return redirect('index')
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES, instance=blog)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = BlogForm(instance=blog)

    return render(request, "edit_blog.html", {"form": form})

@login_required
def delete_blog(request, id):
    # Find the blog with this ID or return 404
    blog = get_object_or_404(Blog, id=id) 
    # Only allow owner or superuser to delete
    if request.user != blog.user and not request.user.is_superuser:
        return redirect('index')  # Unauthorized access

    
    blog.delete()
    
    return redirect('index')





@login_required(login_url='/login/')
def change_password(request):
    msg = ""

    if request.method == "POST":
        old_password = request.POST.get("old_password")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        # Check old password correct
        if not request.user.check_password(old_password):
            msg = "Old password is incorrect"
            return render(request, "change.html", {"msg": msg})

        # Check new passwords match
        if new_password != confirm_password:
            msg = "New passwords do not match"
            return render(request, "change.html", {"msg": msg})

        # Save new password
        request.user.set_password(new_password)
        request.user.save()

        # Keep user logged in after password change
        update_session_auth_hash(request, request.user)

        msg = "Password changed successfully!"
        return render(request, "change.html", {"msg": msg})
    
    

    return render(request, "change.html", {"msg": msg})

def login_user(request):
    msg = ""

    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login_auth(request, user)
            msg = "Logged in successfully!"

            # 🔹 Check if the user came from Create page
            next_url = request.GET.get("next")
            if next_url:
                return redirect(next_url)  # redirect to create
                
                
            # 🔹 Otherwise stay on index (or wherever you want)
            
        else:
            msg = "Invalid username or password"

    return render(request, "login.html", {"msg": msg})

def log_out(request):
    logout(request)
    messages.success(request, "You have logged out.")
    return redirect("login_user")    


def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()

            user.userprofile.mobile = form.cleaned_data['mobile']
            user.userprofile.location = form.cleaned_data['location']
            user.userprofile.save()

            return redirect('login_user')
    else:
        form = SignupForm()

    return render(request, 'signup1.html',{'form':form})

@login_required
def like_blog(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    user = request.user

    if user in blog.dislikes.all():
        blog.dislikes.remove(user)  # Remove dislike if exists

    if user in blog.likes.all():
        blog.likes.remove(user)  # Toggle like off
    else:
        blog.likes.add(user)

    return redirect('index')


@login_required
def dislike_blog(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    user = request.user

    if user in blog.likes.all():
        blog.likes.remove(user)  # Remove like if exists

    if user in blog.dislikes.all():
        blog.dislikes.remove(user)  # Toggle dislike off
    else:
        blog.dislikes.add(user)

    return redirect('index')

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})

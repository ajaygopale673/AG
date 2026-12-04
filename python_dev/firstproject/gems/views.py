from django.shortcuts import render,redirect,get_object_or_404
from django.template import loader
from django.contrib.auth.models import User
from django.contrib.auth.decorators import (
    login_required,permission_required
)
from django.contrib import messages
from .forms import RegisterForm,PostForm
from .models import Post
from django.contrib.auth import login,logout,aauthenticate
# Create your views here.







def register_views(request):
    if request.method=="POST": # method post asel tr 
       form=RegisterForm(request.POST)
       if form.is_valid():
           user=form.save()
           login(request,user)
           messages.success(request,"Registration Successfully")
           return redirect('dashboard')
    else:
        form=RegisterForm()
    return render(request,'blog/register.html',{
        'form':form
    })

def login_view(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=aauthenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")
    return render(request,'blog/login.html')

@login_required
def logout_view(request):
    if request.method=="POST":
        logout(request)
        return redirect('login')
    return redirect('dashboard')

@login_required
def dashboard(request):
    posts=Post.objects.filter(author=request.user)
    return render(request,'blog/dashboard.html',{
        'posts':posts
    })

@login_required
def create_post(req):
    if req.method=="POST":
        form=PostForm(req.Post)
        if form.is_valid():
            Post=form.save(commit=False)
            Post.save()
            messages.success(req,"post created successfully")
            return redirect('dashboard')

    else:
        form=PostForm()
    return render(req,'employees/pot_form.html', {
        
    })
@login_required
@permission_required('employee.can_publish_post',raise_exception=True)
def post_form(request,pk):
    if request.method!="Post":
        return redirect('dashboard')
    Post=get_object_or_404(Post,pk=pk)
    Post.is_published=True
    Post.save()
    messages.success(request,"Post published sucessfully")
    return redirect('dashboard')




def post_detail(request,pk):
    post=get_object_or_404(Post,pk=pk,is_published=True)
    return render(request,'blog/post_detail.html',{
        'post':post
})
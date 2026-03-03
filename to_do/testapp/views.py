from django.shortcuts import render,redirect
# from testapp.forms import TodoForm
from django.contrib.auth.models import User
from testapp.models import Todo
from django.contrib.auth import authenticate, login , logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

import datetime
# Create your views here.

def home(request):


    return render(request,'testapp/home.html')



def signup(request):
    if request.method == 'POST':
        fnm = request.POST.get('fnm')
        email = request.POST.get('email')
        pswd = request.POST.get('pswd')
        
        if User.objects.filter(username=fnm).exists():
            messages.error(request, 'Username already exists. Please choose a different username.')
            return render(request,'testapp/signup.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered. Please use a different email.')
            return render(request,'testapp/signup.html')
        
        myuser= User.objects.create_user(username=fnm,email=email,password=pswd)
        myuser.save()
        messages.success(request, 'Account created successfully! Please login.')
        return redirect('/login/')
    return render(request,'testapp/signup.html')


def loginn(request):
    if request.method == 'POST':
        fnm = request.POST.get('fnm')
        pswd = request.POST.get('pswd')
        userr = authenticate(request,username=fnm,password=pswd)
        if userr is not None:
            login(request,userr)
            return redirect('todo')
        else:
            messages.error(request, 'Invalid username or password. Please try again.')
            return render(request,'testapp/login.html')
    else:
        return render(request,'testapp/login.html')

@login_required
def todopage(request):


    if request.method == 'POST':
        title= request.POST.get('title')

        print(title)
        obj=Todo.objects.create(title=title,User=request.user)
        obj.save()
        # res=Todo.objects.filter(User=request.user).order_by('-date')
        return redirect('todo')

    res=Todo.objects.filter(User=request.user).order_by('-date')
    count=res.count()

    return render(request,'testapp/todo.html',{'res':res,'count':count})

@login_required
def edit(request,id):

    if request.method == 'POST':
        title= request.POST.get('title')
        print(title)
        obj=Todo.objects.get(id=id)
        obj.title=title
        obj.save()
        return redirect('todo')



    obj=Todo.objects.get(id=id)
    return render(request,'testapp/edit.html',{'obj':obj})

@login_required
def delete(request,id):
    title= Todo.objects.get(id=id)
    title.delete()
    return redirect('todo')

def logout1(request):
    logout(request)
    return redirect('/')
    # return render(request,'testapp/logout.html',{'log':log})







# form=TodoForm(request.POST)
#     if form.is_valid():
#         return redirect('login/')
# form = TodoForm()





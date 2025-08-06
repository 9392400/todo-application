from django.shortcuts import redirect, render

from app.models import Table
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
# Create your views here.
@login_required
def home(request):
    tasks=Table.objects.filter(is_completed=False)
    completed_tasks=Table.objects.filter(is_completed=True)
    return render(request,'app/home.html',{'tasks':tasks,'completed_tasks':completed_tasks})
def addTask(request):
    if request.method=="POST":
        task=request.POST.get("Task")
        task1=Table(task=task)
        task1.save()
        return redirect("/")
    return render(request,"app/home.html",{"task1":task1})
def complete(request,id):
    task=Table.objects.get(id=id)
    task.is_completed=True
    task.save()
    return redirect("/")
def incomplete(request,id):
    task=Table.objects.get(id=id)
    task.is_completed=False
    task.save()
    return redirect("/")
def updateData(request,id):
    d=Table.objects.get(id=id)
    if request.method=="POST":
       task=request.POST.get("Task")
       x=Table.objects.get(id=id)
       x.task=task
       x.save()
       return redirect("/")
    return render(request,"app/edit.html",{'d':d})
def delete(request,id):
    d=Table.objects.get(id=id)
    d.delete()
    return redirect("/")
def register(request):
    data=UserCreationForm(request.POST)
    return render(request,'app/register.html',{'data':data})

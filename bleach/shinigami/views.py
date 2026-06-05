from django.shortcuts import render,redirect,get_object_or_404
from .models import data
from django.contrib import messages

def home(request):
    return render(request,'homepage.html')

def form(request):
    user=data.objects.all()
    
    if request.method=='POST':
        firname=request.POST.get('fname')
        lasname=request.POST.get('lname')
        Gender=request.POST.get('gender')
        Age=request.POST.get('age')
        photo=request.FILES.get('photo')
         
        
        if not all([firname,lasname,Age,
                   Gender,photo]):
            messages.error(request,'All fields are required')
            return redirect('click')
        else:
        
        
         s=data.objects.create(firstname=firname,lastname=lasname,gender=Gender,
                              age=Age,photo=photo)
         s.save()
         messages.success(request,'registration was successful')
         user=data.objects.all()

    return render(request,'forms.html',{'d':user})
   

     
def viewtable(request):
    user=data.objects.all()
    return render(request,'forms.html',{'d':user})


def viewdelete(request,id):
    data.objects.filter(id=id).delete()
    return redirect('view')

def viewedit(request,id):
    ed=get_object_or_404(data,id=id)
    if request.method=='POST':
        ed.firstname=request.POST['fname']
        ed.lastname=request.POST.get('lname')
        ed.age=request.POST.get('age')
        ed.gender=request.POST.get('gender')
        if 'photo' in request.FILES:
         ed.photo=request.FILES['photo']
        ed.save()
        return redirect('view')
    return render(request,'editz.html',{'data':ed})  

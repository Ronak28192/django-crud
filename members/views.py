from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.template import loader
from .models import Member

# Create your views here.

def index(req):
    template = loader.get_template("index.html") 
    data = Member.objects.all()
    context = {
                    'memberslist': data,
              }
    return HttpResponse(template.render(context,req))

def insert(req):
    template = loader.get_template("add.html") 
    return HttpResponse(template.render({}, req))


def insert_record(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        city = request.POST.get('city')
        Member.objects.create(
            name=name,
            email=email,
            city=city,            
        )
        return redirect('/index/')
        # return HttpResponse("Record Inserted Successfully")
    return render(request, 'index.html')

def delete(request,id):
    member = get_object_or_404(Member, pk=id)
    member.delete()
    return redirect('/index/')

def edit(req,id):
    template = loader.get_template("edit.html") 
    return HttpResponse(template.render({}, req))

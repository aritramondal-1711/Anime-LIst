from django.shortcuts import render, redirect
from .models import anime_model
from django.http import HttpResponse

# Create your views here.
def anime_view(req):
    animes=anime_model.objects.all()
    return render(req,"index.html",{"animes":animes})

def anime_add(req):
    if req.method=="POST":
        name=req.POST.get('name')
        description="na"
        poster=req.POST.get('poster')
        url=req.POST.get('url')

        anime_model.objects.create(name=name,description=description,poster=poster,url=url)

        animes=anime_model.objects.all()
        return redirect("/",{"animes":animes})
    else:
        return HttpResponse("This Site Does not handle this type of request .....")
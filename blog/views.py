from django.shortcuts import render, redirect
from .forms import AutorForm, CategoriaForm, PostForm, BuscarPostForm
from .models import Post


def home(request):
    return render(request, "home.html")


def nuevo_autor(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = AutorForm()
    return render(request, "autor_form.html", {"form": form})


def nueva_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = CategoriaForm()
    return render(request, "categoria_form.html", {"form": form})


def nuevo_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = PostForm()
    return render(request, "post_form.html", {"form": form})


def buscar_post(request):
    resultados = None
    form = BuscarPostForm(request.GET or None)

    if form.is_valid():
        titulo = form.cleaned_data["titulo"]
        resultados = Post.objects.filter(titulo__icontains=titulo)

    return render(request, "buscar.html", {"form": form, "resultados": resultados})

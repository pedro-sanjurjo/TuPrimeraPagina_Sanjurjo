from django.shortcuts import render, redirect
from .forms import AutorForm, CategoriaForm, PostForm, BuscarPostForm
from .models import Post

def inicio(request):
    return render(request, 'blog/inicio.html')


def crear_autor(request):
    form = AutorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('inicio')
    return render(request, 'blog/form.html', {'form': form, 'titulo': 'Crear Autor'})


def crear_categoria(request):
    form = CategoriaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('inicio')
    return render(request, 'blog/form.html', {'form': form, 'titulo': 'Crear Categoría'})


def crear_post(request):
    form = PostForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('inicio')
    return render(request, 'blog/form.html', {'form': form, 'titulo': 'Crear Post'})


def buscar_post(request):
    posts = []
    form = BuscarPostForm(request.GET or None)
    if form.is_valid():
        titulo = form.cleaned_data['titulo']
        posts = Post.objects.filter(titulo__icontains=titulo)

    return render(request, 'blog/buscar.html', {'form': form, 'posts': posts})

# Create your views here.

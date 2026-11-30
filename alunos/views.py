from django.shortcuts import render, redirect
from .models import Aluno, Curso
from .forms import ProdutoForm


def listar_alunos(request):
    alunos = Aluno.objects.all()
    return render(request, 'alunos.html', {'alunos': alunos})


def listar_cursos(request):
    cursos = Curso.objects.all()
    return render(request, 'cursos.html', {'cursos': cursos})

def produto_new(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('produto_new')

    else:
        form = ProdutoForm()

    return render(request, 'produto_form.html', {'form': form})
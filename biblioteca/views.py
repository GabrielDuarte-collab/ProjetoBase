from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Count
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import EmprestimoForm, LivroForm
from .models import Emprestimo, Livro


class SalvarMixin(SuccessMessageMixin):
    template_name = "biblioteca/form.html"
    success_message = "Registro salvo com sucesso."


class ExcluirMixin(SuccessMessageMixin):
    template_name = "biblioteca/confirm_delete.html"
    success_message = "Registro excluído com sucesso."


class LivroMixin:
    model = Livro
    success_url = reverse_lazy("biblioteca:livro_list")


class EmprestimoMixin:
    model = Emprestimo
    success_url = reverse_lazy("biblioteca:emprestimo_list")


class LivroList(ListView):
    def get_queryset(self):
        return Livro.objects.annotate(total=Count("emprestimo")).order_by("titulo")


class LivroCreate(LivroMixin, SalvarMixin, CreateView):
    form_class = LivroForm
    extra_context = {"titulo_pagina": "Novo livro"}


class LivroUpdate(LivroMixin, SalvarMixin, UpdateView):
    form_class = LivroForm
    extra_context = {"titulo_pagina": "Editar livro"}


class LivroDelete(LivroMixin, ExcluirMixin, DeleteView):
    pass


class EmprestimoList(ListView):
    def get_queryset(self):
        emprestimos = Emprestimo.objects.select_related("livro").order_by("-data_emprestimo")
        livro = self.request.GET.get("livro", "")
        if livro.isdecimal():
            emprestimos = emprestimos.filter(livro_id=livro)
        return emprestimos


class EmprestimoCreate(EmprestimoMixin, SalvarMixin, CreateView):
    form_class = EmprestimoForm
    extra_context = {"titulo_pagina": "Novo empréstimo"}

    def get_initial(self):
        return {"data_emprestimo": timezone.localdate()}


class EmprestimoUpdate(EmprestimoMixin, SalvarMixin, UpdateView):
    form_class = EmprestimoForm
    extra_context = {"titulo_pagina": "Editar empréstimo"}


class EmprestimoDelete(EmprestimoMixin, ExcluirMixin, DeleteView):
    pass

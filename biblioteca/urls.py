from django.urls import path

from . import views

app_name = "biblioteca"

urlpatterns = [
    path("", views.LivroList.as_view(), name="livro_list"),
    path("livros/novo/", views.LivroCreate.as_view(), name="livro_create"),
    path("livros/<int:pk>/editar/", views.LivroUpdate.as_view(), name="livro_update"),
    path("livros/<int:pk>/excluir/", views.LivroDelete.as_view(), name="livro_delete"),
    path("emprestimos/", views.EmprestimoList.as_view(), name="emprestimo_list"),
    path("emprestimos/novo/", views.EmprestimoCreate.as_view(), name="emprestimo_create"),
    path("emprestimos/<int:pk>/editar/", views.EmprestimoUpdate.as_view(), name="emprestimo_update"),
    path("emprestimos/<int:pk>/excluir/", views.EmprestimoDelete.as_view(), name="emprestimo_delete"),
]

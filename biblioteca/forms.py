from django import forms

from .models import Emprestimo, Livro


class BootstrapForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                css = "form-check-input"
            elif isinstance(widget, forms.Select):
                css = "form-select"
            else:
                css = "form-control"
            widget.attrs["class"] = css


class LivroForm(BootstrapForm):
    class Meta:
        model = Livro
        fields = ["titulo", "autor"]
        labels = {"titulo": "Título"}


class EmprestimoForm(BootstrapForm):
    class Meta:
        model = Emprestimo
        fields = ["livro", "leitor", "data_emprestimo", "devolvido"]
        labels = {"data_emprestimo": "Data do empréstimo"}
        widgets = {
            "data_emprestimo": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }
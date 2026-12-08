from django.db import models 

class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.titulo} - {self.autor}"


class Emprestimo(models.Model):
    livro = models.ForeignKey(Livro, on_delete=models.CASCADE)
    leitor = models.CharField(max_length=150)
    data_emprestimo = models.DateField()
    devolvido = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.livro.titulo} emprestado para {self.leitor}"
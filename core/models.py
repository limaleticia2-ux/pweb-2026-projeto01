from django.db import models


class InformacoesSite(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    autores = models.CharField(max_length=200)
    materia = models.CharField(max_length=100)
    ano = models.PositiveIntegerField()

    def __str__(self):
        return self.titulo


class Jogadora(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.PositiveIntegerField()
    posicao = models.CharField(max_length=50)
    nascimento = models.CharField(max_length=100)
    foto = models.CharField(max_length=255)

    def __str__(self):
        return self.nome

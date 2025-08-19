from django.db import models
class Quadra(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    tipo = models.CharField(max_length=50)
    imagem = models.ImageField(upload_to='quadras_imagens/')
    endereco = models.CharField(max_length=255, blank=True, null=True)
    estrutura_fisica = models.TextField(blank=True, null=True)
    informacoes_jogos = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome

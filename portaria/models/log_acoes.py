from django.db import models
from django.contrib.auth.models import User

class LogAcao(models.Model):
    usuario = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    acao = models.CharField(max_length=255)
    detalhes = models.TextField(blank=True, null=True)
    ip = models.CharField(max_length=50)
    data = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Log de Ação"
        verbose_name_plural = "Logs de Ações"
        ordering = ['-data']

    def __str__(self):
        return f"{self.data} - {self.usuario} - {self.acao}"

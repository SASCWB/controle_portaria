from django.contrib import admin
from .models import Motorista, Veiculo, RegistroPortaria, LogAcao

@admin.register(Motorista)
class MotoristaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'cpf', 'telefone', 'ativo', 'data_cadastro']
    list_filter = ['ativo', 'data_cadastro']
    search_fields = ['nome', 'cpf', 'telefone']
    ordering = ['nome']


@admin.register(Veiculo)
class VeiculoAdmin(admin.ModelAdmin):
    list_display = ['placa', 'marca', 'modelo', 'tipo', 'ano', 'km_atual', 'ativo']
    list_filter = ['tipo', 'ativo', 'marca']
    search_fields = ['placa', 'marca', 'modelo']
    ordering = ['placa']


@admin.register(RegistroPortaria)
class RegistroPortariaAdmin(admin.ModelAdmin):
    list_display = ['veiculo', 'motorista', 'tipo_movimento', 'data_hora_entrada', 'data_hora_saida', 'km_rodado', 'finalizado']
    list_filter = ['tipo_movimento', 'finalizado', 'data_registro']
    search_fields = ['veiculo__placa', 'motorista__nome', 'destino']
    ordering = ['-data_registro']
    readonly_fields = ['km_rodado', 'tempo_fora', 'data_registro', 'usuario_registro']


from .models import Visitante, RegistroPessoa


@admin.register(Visitante)
class VisitanteAdmin(admin.ModelAdmin):
    list_display = ['nome', 'documento', 'tipo', 'empresa', 'telefone', 'cadastrado_em']
    list_filter = ['tipo', 'cadastrado_em']
    search_fields = ['nome', 'documento', 'empresa']
    ordering = ['nome']


@admin.register(RegistroPessoa)
class RegistroPessoaAdmin(admin.ModelAdmin):
    list_display = ['get_nome_pessoa', 'tipo_pessoa', 'data_hora_entrada', 'data_hora_saida', 'pessoa_visitada', 'finalizado']
    list_filter = ['tipo_pessoa', 'finalizado', 'data_registro']
    search_fields = ['motorista__nome', 'visitante__nome', 'pessoa_visitada']
    ordering = ['-data_registro']
    readonly_fields = ['tempo_permanencia', 'data_registro', 'usuario_registro']



@admin.register(LogAcao)
class LogAcaoAdmin(admin.ModelAdmin):
    list_display = ('data', 'usuario', 'acao', 'ip')
    search_fields = ('usuario__username', 'acao', 'detalhes', 'ip')
    list_filter = ('acao', 'data')

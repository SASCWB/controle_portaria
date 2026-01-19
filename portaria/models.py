from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Motorista(models.Model):
    """Modelo para cadastro de motoristas"""
    nome = models.CharField(max_length=200, verbose_name="Nome Completo")
    cpf = models.CharField(max_length=14, unique=True, verbose_name="CPF")
    telefone = models.CharField(max_length=20, blank=True, verbose_name="Telefone")
    email = models.EmailField(blank=True, verbose_name="E-mail")
    ativo = models.BooleanField(default=True, verbose_name="Ativo")
    data_cadastro = models.DateTimeField(auto_now_add=True, verbose_name="Data de Cadastro")
    
    class Meta:
        verbose_name = "Motorista"
        verbose_name_plural = "Motoristas"
        ordering = ['nome']
    
    def __str__(self):
        return f"{self.nome} - {self.cpf}"


class Veiculo(models.Model):
    """Modelo para cadastro de veículos da empresa"""
    TIPO_CHOICES = [
        ('CARRO', 'Carro'),
        ('MOTO', 'Moto'),
        ('CAMINHAO', 'Caminhão'),
        ('VAN', 'Van'),
        ('ONIBUS', 'Ônibus'),
        ('OUTRO', 'Outro'),
    ]
    
    placa = models.CharField(max_length=10, unique=True, verbose_name="Placa")
    modelo = models.CharField(max_length=100, verbose_name="Modelo")
    marca = models.CharField(max_length=100, verbose_name="Marca")
    ano = models.IntegerField(verbose_name="Ano")
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='CARRO', verbose_name="Tipo")
    cor = models.CharField(max_length=50, blank=True, verbose_name="Cor")
    km_atual = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="KM Atual")
    ativo = models.BooleanField(default=True, verbose_name="Ativo")
    observacoes = models.TextField(blank=True, verbose_name="Observações")
    data_cadastro = models.DateTimeField(auto_now_add=True, verbose_name="Data de Cadastro")
    
    class Meta:
        verbose_name = "Veículo"
        verbose_name_plural = "Veículos"
        ordering = ['placa']
    
    def __str__(self):
        return f"{self.placa} - {self.marca} {self.modelo}"


class RegistroPortaria(models.Model):
    """Modelo para registro de entradas e saídas de veículos"""
    TIPO_MOVIMENTO_CHOICES = [
        ('ENTRADA', 'Entrada'),
        ('SAIDA', 'Saída'),
    ]
    
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE, verbose_name="Veículo")
    motorista = models.ForeignKey(Motorista, on_delete=models.CASCADE, verbose_name="Motorista")
    tipo_movimento = models.CharField(max_length=10, choices=TIPO_MOVIMENTO_CHOICES, verbose_name="Tipo de Movimento")
    
    # Dados de entrada
    data_hora_entrada = models.DateTimeField(null=True, blank=True, verbose_name="Data/Hora Entrada")
    km_entrada = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="KM Entrada")
    
    # Dados de saída
    data_hora_saida = models.DateTimeField(null=True, blank=True, verbose_name="Data/Hora Saída")
    km_saida = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="KM Saída")
    
    # Campos calculados
    km_rodado = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="KM Rodado")
    tempo_fora = models.DurationField(null=True, blank=True, verbose_name="Tempo Fora")
    
    # Informações adicionais
    destino = models.CharField(max_length=200, blank=True, verbose_name="Destino")
    motivo = models.TextField(blank=True, verbose_name="Motivo/Observações")
    
    # Controle
    usuario_registro = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name="Registrado por")
    data_registro = models.DateTimeField(auto_now_add=True, verbose_name="Data do Registro")
    finalizado = models.BooleanField(default=False, verbose_name="Finalizado")
    
    class Meta:
        verbose_name = "Registro de Portaria"
        verbose_name_plural = "Registros de Portaria"
        ordering = ['-data_registro']
    
    def __str__(self):
        return f"{self.veiculo.placa} - {self.tipo_movimento} - {self.data_registro.strftime('%d/%m/%Y %H:%M')}"
    
    def save(self, *args, **kwargs):
        """Calcula KM rodado e tempo fora automaticamente"""
        if self.km_entrada and self.km_saida:
            self.km_rodado = self.km_saida - self.km_entrada
        
        if self.data_hora_entrada and self.data_hora_saida:
            self.tempo_fora = self.data_hora_saida - self.data_hora_entrada
            self.finalizado = True
        
        super().save(*args, **kwargs)
        
        # Atualiza KM atual do veículo
        if self.km_saida and self.finalizado:
            self.veiculo.km_atual = self.km_saida
            self.veiculo.save()


class Visitante(models.Model):
    """Modelo para cadastro de visitantes e pessoas externas"""
    TIPO_VISITANTE_CHOICES = [
        ('VISITANTE', 'Visitante'),
        ('PRESTADOR', 'Prestador de Serviço'),
        ('FORNECEDOR', 'Fornecedor'),
        ('ENTREGADOR', 'Entregador'),
        ('OUTRO', 'Outro'),
    ]
    
    nome = models.CharField(max_length=200, verbose_name="Nome Completo")
    documento = models.CharField(max_length=20, verbose_name="RG/CPF/CNH")
    telefone = models.CharField(max_length=20, blank=True, verbose_name="Telefone")
    empresa = models.CharField(max_length=200, blank=True, verbose_name="Empresa")
    tipo = models.CharField(max_length=20, choices=TIPO_VISITANTE_CHOICES, default='VISITANTE', verbose_name="Tipo")
    foto = models.ImageField(upload_to='visitantes/', blank=True, null=True, verbose_name="Foto")
    observacoes = models.TextField(blank=True, verbose_name="Observações")
    cadastrado_em = models.DateTimeField(auto_now_add=True, verbose_name="Cadastrado em")
    
    class Meta:
        verbose_name = "Visitante"
        verbose_name_plural = "Visitantes"
        ordering = ['nome']
    
    def __str__(self):
        return f"{self.nome} - {self.documento}"


class RegistroPessoa(models.Model):
    """Modelo para registro de entrada e saída de pessoas"""
    TIPO_PESSOA_CHOICES = [
        ('FUNCIONARIO', 'Funcionário'),
        ('VISITANTE', 'Visitante'),
    ]
    
    # Identificação
    tipo_pessoa = models.CharField(max_length=20, choices=TIPO_PESSOA_CHOICES, verbose_name="Tipo de Pessoa")
    
    # Para funcionários (motoristas)
    motorista = models.ForeignKey(
        Motorista, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        verbose_name="Funcionário"
    )
    
    # Para visitantes
    visitante = models.ForeignKey(
        Visitante, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        verbose_name="Visitante"
    )
    
    # Dados de entrada
    data_hora_entrada = models.DateTimeField(verbose_name="Data/Hora Entrada")
    
    # Dados de saída
    data_hora_saida = models.DateTimeField(null=True, blank=True, verbose_name="Data/Hora Saída")
    
    # Informações adicionais
    pessoa_visitada = models.CharField(max_length=200, blank=True, verbose_name="Pessoa/Setor Visitado")
    motivo = models.TextField(blank=True, verbose_name="Motivo da Visita")
    autorizador = models.CharField(max_length=200, blank=True, verbose_name="Autorizado por")
    
    # Controle de materiais/equipamentos
    trouxe_materiais = models.BooleanField(default=False, verbose_name="Trouxe Materiais/Equipamentos")
    descricao_materiais = models.TextField(blank=True, verbose_name="Descrição dos Materiais")
    levou_materiais = models.BooleanField(default=False, verbose_name="Levou Materiais/Equipamentos")
    descricao_materiais_saida = models.TextField(blank=True, verbose_name="Materiais na Saída")
    
    # Controle de credencial/crachá
    numero_cracha = models.CharField(max_length=20, blank=True, verbose_name="Nº Crachá/Credencial")
    cracha_devolvido = models.BooleanField(default=False, verbose_name="Crachá Devolvido")
    
    # Tempo de permanência
    tempo_permanencia = models.DurationField(null=True, blank=True, verbose_name="Tempo de Permanência")
    
    # Controle
    usuario_registro = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name="Registrado por")
    data_registro = models.DateTimeField(auto_now_add=True, verbose_name="Data do Registro")
    finalizado = models.BooleanField(default=False, verbose_name="Finalizado")
    
    class Meta:
        verbose_name = "Registro de Pessoa"
        verbose_name_plural = "Registros de Pessoas"
        ordering = ['-data_registro']
    
    def __str__(self):
        nome = self.motorista.nome if self.motorista else (self.visitante.nome if self.visitante else "Desconhecido")
        return f"{nome} - {self.get_tipo_pessoa_display()} - {self.data_registro.strftime('%d/%m/%Y %H:%M')}"
    
    def save(self, *args, **kwargs):
        """Calcula tempo de permanência automaticamente"""
        if self.data_hora_entrada and self.data_hora_saida:
            self.tempo_permanencia = self.data_hora_saida - self.data_hora_entrada
            self.finalizado = True
        
        super().save(*args, **kwargs)
    
    def get_nome_pessoa(self):
        """Retorna o nome da pessoa independente do tipo"""
        if self.motorista:
            return self.motorista.nome
        elif self.visitante:
            return self.visitante.nome
        return "Não identificado"
    
    def get_documento_pessoa(self):
        """Retorna o documento da pessoa"""
        if self.motorista:
            return self.motorista.cpf
        elif self.visitante:
            return self.visitante.documento
        return "-"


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
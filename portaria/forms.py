from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Motorista, Veiculo, RegistroPortaria


class MotoristaForm(forms.ModelForm):
    class Meta:
        model = Motorista
        fields = ['nome', 'cpf', 'telefone', 'email', 'ativo']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome completo'}),
            'cpf': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '000.000.000-00'}),
            'telefone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '(00) 00000-0000'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@exemplo.com'}),
            'ativo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class VeiculoForm(forms.ModelForm):
    class Meta:
        model = Veiculo
        fields = ['placa', 'modelo', 'marca', 'ano', 'tipo', 'cor', 'km_atual', 'ativo', 'observacoes']
        widgets = {
            'placa': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ABC-1234'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Gol'}),
            'marca': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Volkswagen'}),
            'ano': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '2024'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'cor': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Branco'}),
            'km_atual': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0.00', 'step': '0.01'}),
            'ativo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'observacoes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Observações adicionais'}),
        }


class RegistroSaidaForm(forms.ModelForm):
    class Meta:
        model = RegistroPortaria
        fields = ['veiculo', 'motorista', 'data_hora_entrada', 'km_entrada', 'destino', 'motivo']
        widgets = {
            'veiculo': forms.Select(attrs={'class': 'form-select'}),
            'motorista': forms.Select(attrs={'class': 'form-select'}),
            'data_hora_entrada': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'km_entrada': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'KM de saída', 'step': '0.01'}),
            'destino': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Para onde vai?'}),
            'motivo': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Motivo da saída'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['veiculo'].queryset = Veiculo.objects.filter(ativo=True)
        self.fields['motorista'].queryset = Motorista.objects.filter(ativo=True)


class RegistroEntradaForm(forms.ModelForm):
    class Meta:
        model = RegistroPortaria
        fields = ['data_hora_saida', 'km_saida']
        widgets = {
            'data_hora_saida': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'km_saida': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'KM de retorno', 'step': '0.01'}),
        }


class RelatorioFiltroForm(forms.Form):
    data_inicio = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label='Data Início'
    )
    data_fim = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label='Data Fim'
    )
    veiculo = forms.ModelChoiceField(
        queryset=Veiculo.objects.all(),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Veículo'
    )
    motorista = forms.ModelChoiceField(
        queryset=Motorista.objects.all(),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Motorista'
    )
    finalizado = forms.ChoiceField(
        choices=[('', 'Todos'), ('True', 'Finalizados'), ('False', 'Pendentes')],
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Status'
    )


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Usuário'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Senha'})
    )


from .models import Visitante, RegistroPessoa


class VisitanteForm(forms.ModelForm):
    class Meta:
        model = Visitante
        fields = ['nome', 'documento', 'telefone', 'empresa', 'tipo', 'foto', 'observacoes']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome completo'}),
            'documento': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'RG, CPF ou CNH'}),
            'telefone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '(00) 00000-0000'}),
            'empresa': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome da empresa'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'foto': forms.FileInput(attrs={'class': 'form-control'}),
            'observacoes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Observações adicionais'}),
        }


class RegistroPessoaEntradaForm(forms.ModelForm):
    """Formulário para registrar entrada de pessoa"""
    class Meta:
        model = RegistroPessoa
        fields = ['tipo_pessoa', 'motorista', 'visitante', 'data_hora_entrada', 'pessoa_visitada', 
                  'motivo', 'autorizador', 'trouxe_materiais', 'descricao_materiais', 'numero_cracha']
        widgets = {
            'tipo_pessoa': forms.Select(attrs={'class': 'form-select', 'onchange': 'togglePessoaFields()'}),
            'motorista': forms.Select(attrs={'class': 'form-select', 'id': 'id_motorista_field'}),
            'visitante': forms.Select(attrs={'class': 'form-select', 'id': 'id_visitante_field'}),
            'data_hora_entrada': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'pessoa_visitada': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome ou setor'}),
            'motivo': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Motivo da visita'}),
            'autorizador': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Quem autorizou a entrada'}),
            'trouxe_materiais': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'descricao_materiais': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Descreva os materiais/equipamentos'}),
            'numero_cracha': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Número do crachá entregue'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['motorista'].queryset = Motorista.objects.filter(ativo=True)
        self.fields['visitante'].queryset = Visitante.objects.all()
        self.fields['motorista'].required = False
        self.fields['visitante'].required = False


class RegistroPessoaSaidaForm(forms.ModelForm):
    """Formulário para registrar saída de pessoa"""
    class Meta:
        model = RegistroPessoa
        fields = ['data_hora_saida', 'levou_materiais', 'descricao_materiais_saida', 'cracha_devolvido']
        widgets = {
            'data_hora_saida': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'levou_materiais': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'descricao_materiais_saida': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Descreva os materiais levados'}),
            'cracha_devolvido': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class RelatorioPessoasFiltroForm(forms.Form):
    data_inicio = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label='Data Início'
    )
    data_fim = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label='Data Fim'
    )
    tipo_pessoa = forms.ChoiceField(
        choices=[('', 'Todos'), ('FUNCIONARIO', 'Funcionários'), ('VISITANTE', 'Visitantes')],
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Tipo'
    )
    visitante = forms.ModelChoiceField(
        queryset=Visitante.objects.all(),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Visitante'
    )
    finalizado = forms.ChoiceField(
        choices=[('', 'Todos'), ('True', 'Finalizados'), ('False', 'Dentro da Empresa')],
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Status'
    )

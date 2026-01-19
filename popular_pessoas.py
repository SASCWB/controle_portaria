import os
import django
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portaria_project.settings')
django.setup()

from portaria.models import Visitante, RegistroPessoa, Motorista
from django.contrib.auth.models import User
from django.utils import timezone

print("Populando banco de dados com dados de pessoas...")

# Criar visitantes
visitantes_data = [
    {
        "nome": "Carlos Mendes",
        "documento": "12.345.678-9",
        "telefone": "(11) 99876-5432",
        "empresa": "Tech Solutions Ltda",
        "tipo": "PRESTADOR"
    },
    {
        "nome": "Fernanda Lima",
        "documento": "98.765.432-1",
        "telefone": "(11) 98765-4321",
        "empresa": "Consultoria ABC",
        "tipo": "VISITANTE"
    },
    {
        "nome": "Roberto Santos",
        "documento": "45.678.912-3",
        "telefone": "(11) 97654-3210",
        "empresa": "Fornecedora XYZ",
        "tipo": "FORNECEDOR"
    },
    {
        "nome": "Juliana Costa",
        "documento": "78.912.345-6",
        "telefone": "(11) 96543-2109",
        "empresa": "iFood",
        "tipo": "ENTREGADOR"
    },
    {
        "nome": "Marcos Silva",
        "documento": "32.165.498-7",
        "telefone": "(11) 95432-1098",
        "empresa": "",
        "tipo": "VISITANTE"
    },
]

visitantes = []
for data in visitantes_data:
    visitante, created = Visitante.objects.get_or_create(
        documento=data["documento"],
        defaults=data
    )
    visitantes.append(visitante)
    if created:
        print(f"✓ Visitante criado: {visitante.nome}")

# Buscar motoristas e usuário
motoristas = list(Motorista.objects.all()[:2])
user = User.objects.get(username='admin')
agora = timezone.now()

# Criar registros de pessoas finalizados
registros_finalizados = [
    {
        "tipo_pessoa": "VISITANTE",
        "visitante": visitantes[0],
        "data_hora_entrada": agora - timedelta(days=3, hours=10),
        "data_hora_saida": agora - timedelta(days=3, hours=14, minutes=30),
        "pessoa_visitada": "Departamento de TI",
        "motivo": "Manutenção de servidores",
        "autorizador": "João Silva",
        "numero_cracha": "V001",
        "cracha_devolvido": True,
        "trouxe_materiais": True,
        "descricao_materiais": "Notebook e ferramentas"
    },
    {
        "tipo_pessoa": "VISITANTE",
        "visitante": visitantes[1],
        "data_hora_entrada": agora - timedelta(days=2, hours=9),
        "data_hora_saida": agora - timedelta(days=2, hours=11, minutes=45),
        "pessoa_visitada": "Diretoria",
        "motivo": "Reunião de consultoria",
        "autorizador": "Maria Santos",
        "numero_cracha": "V002",
        "cracha_devolvido": True,
        "trouxe_materiais": False,
    },
    {
        "tipo_pessoa": "FUNCIONARIO",
        "motorista": motoristas[0] if motoristas else None,
        "data_hora_entrada": agora - timedelta(days=1, hours=8),
        "data_hora_saida": agora - timedelta(days=1, hours=18),
        "pessoa_visitada": "",
        "motivo": "Expediente normal",
        "numero_cracha": "F001",
        "cracha_devolvido": True,
    },
    {
        "tipo_pessoa": "VISITANTE",
        "visitante": visitantes[3],
        "data_hora_entrada": agora - timedelta(hours=5),
        "data_hora_saida": agora - timedelta(hours=4, minutes=50),
        "pessoa_visitada": "Recepção",
        "motivo": "Entrega de alimentos",
        "numero_cracha": "V003",
        "cracha_devolvido": True,
        "levou_materiais": True,
        "descricao_materiais_saida": "Sacolas térmicas vazias"
    },
]

for data in registros_finalizados:
    registro, created = RegistroPessoa.objects.get_or_create(
        tipo_pessoa=data["tipo_pessoa"],
        data_hora_entrada=data["data_hora_entrada"],
        defaults={
            **data,
            "usuario_registro": user,
            "finalizado": True
        }
    )
    if created:
        nome = registro.get_nome_pessoa()
        print(f"✓ Registro finalizado criado: {nome} - {registro.data_hora_entrada.strftime('%d/%m/%Y')}")

# Criar registros pendentes (pessoas dentro da empresa)
registros_pendentes = [
    {
        "tipo_pessoa": "VISITANTE",
        "visitante": visitantes[2],
        "data_hora_entrada": agora - timedelta(hours=2, minutes=30),
        "pessoa_visitada": "Almoxarifado",
        "motivo": "Entrega de materiais",
        "autorizador": "Pedro Oliveira",
        "numero_cracha": "V004",
        "trouxe_materiais": True,
        "descricao_materiais": "Caixas com material de escritório"
    },
    {
        "tipo_pessoa": "VISITANTE",
        "visitante": visitantes[4],
        "data_hora_entrada": agora - timedelta(hours=1),
        "pessoa_visitada": "RH",
        "motivo": "Entrevista de emprego",
        "autorizador": "Ana Costa",
        "numero_cracha": "V005",
    },
]

if motoristas and len(motoristas) > 1:
    registros_pendentes.append({
        "tipo_pessoa": "FUNCIONARIO",
        "motorista": motoristas[1],
        "data_hora_entrada": agora - timedelta(hours=3),
        "pessoa_visitada": "",
        "motivo": "Expediente",
        "numero_cracha": "F002",
    })

for data in registros_pendentes:
    registro, created = RegistroPessoa.objects.get_or_create(
        tipo_pessoa=data["tipo_pessoa"],
        data_hora_entrada=data["data_hora_entrada"],
        defaults={
            **data,
            "usuario_registro": user,
            "finalizado": False
        }
    )
    if created:
        nome = registro.get_nome_pessoa()
        print(f"✓ Registro pendente criado: {nome} - Entrou às {registro.data_hora_entrada.strftime('%H:%M')}")

print("\n✅ Dados de pessoas populados com sucesso!")
print(f"\nResumo:")
print(f"- {Visitante.objects.count()} visitantes cadastrados")
print(f"- {RegistroPessoa.objects.count()} registros de pessoas")
print(f"- {RegistroPessoa.objects.filter(finalizado=False).count()} pessoas atualmente dentro da empresa")

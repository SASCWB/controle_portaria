import os
import django
from datetime import datetime, timedelta
from decimal import Decimal

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portaria_project.settings')
django.setup()

from portaria.models import Motorista, Veiculo, RegistroPortaria
from django.contrib.auth.models import User

print("Populando banco de dados com dados de exemplo...")

# Criar motoristas
motoristas_data = [
    {"nome": "João Silva", "cpf": "123.456.789-00", "telefone": "(11) 98765-4321", "email": "joao@empresa.com"},
    {"nome": "Maria Santos", "cpf": "987.654.321-00", "telefone": "(11) 98765-1234", "email": "maria@empresa.com"},
    {"nome": "Pedro Oliveira", "cpf": "456.789.123-00", "telefone": "(11) 98765-5678", "email": "pedro@empresa.com"},
    {"nome": "Ana Costa", "cpf": "789.123.456-00", "telefone": "(11) 98765-8765", "email": "ana@empresa.com"},
]

motoristas = []
for data in motoristas_data:
    motorista, created = Motorista.objects.get_or_create(cpf=data["cpf"], defaults=data)
    motoristas.append(motorista)
    if created:
        print(f"✓ Motorista criado: {motorista.nome}")

# Criar veículos
veiculos_data = [
    {"placa": "ABC-1234", "modelo": "Gol", "marca": "Volkswagen", "ano": 2020, "tipo": "CARRO", "cor": "Branco", "km_atual": 45000},
    {"placa": "DEF-5678", "modelo": "Onix", "marca": "Chevrolet", "ano": 2021, "tipo": "CARRO", "cor": "Prata", "km_atual": 32000},
    {"placa": "GHI-9012", "modelo": "HR-V", "marca": "Honda", "ano": 2022, "tipo": "CARRO", "cor": "Preto", "km_atual": 28000},
    {"placa": "JKL-3456", "modelo": "Ducato", "marca": "Fiat", "ano": 2019, "tipo": "VAN", "cor": "Branco", "km_atual": 78000},
    {"placa": "MNO-7890", "modelo": "Cargo 816", "marca": "Ford", "ano": 2018, "tipo": "CAMINHAO", "cor": "Branco", "km_atual": 125000},
]

veiculos = []
for data in veiculos_data:
    veiculo, created = Veiculo.objects.get_or_create(placa=data["placa"], defaults=data)
    veiculos.append(veiculo)
    if created:
        print(f"✓ Veículo criado: {veiculo.placa} - {veiculo.marca} {veiculo.modelo}")

# Criar registros de portaria (finalizados)
user = User.objects.get(username='admin')
hoje = datetime.now()

registros_finalizados = [
    {
        "veiculo": veiculos[0],
        "motorista": motoristas[0],
        "data_hora_entrada": hoje - timedelta(days=5, hours=8),
        "km_entrada": Decimal("44800"),
        "data_hora_saida": hoje - timedelta(days=5, hours=17),
        "km_saida": Decimal("44950"),
        "destino": "Cliente - Centro",
        "motivo": "Reunião com cliente"
    },
    {
        "veiculo": veiculos[1],
        "motorista": motoristas[1],
        "data_hora_entrada": hoje - timedelta(days=4, hours=9),
        "km_entrada": Decimal("31500"),
        "data_hora_saida": hoje - timedelta(days=4, hours=18),
        "km_saida": Decimal("31720"),
        "destino": "Fornecedor - Zona Sul",
        "motivo": "Buscar materiais"
    },
    {
        "veiculo": veiculos[2],
        "motorista": motoristas[2],
        "data_hora_entrada": hoje - timedelta(days=3, hours=7, minutes=30),
        "km_entrada": Decimal("27800"),
        "data_hora_saida": hoje - timedelta(days=3, hours=16, minutes=45),
        "km_saida": Decimal("28050"),
        "destino": "Obra - Zona Leste",
        "motivo": "Vistoria de obra"
    },
    {
        "veiculo": veiculos[3],
        "motorista": motoristas[3],
        "data_hora_entrada": hoje - timedelta(days=2, hours=6),
        "km_entrada": Decimal("77500"),
        "data_hora_saida": hoje - timedelta(days=2, hours=19),
        "km_saida": Decimal("77850"),
        "destino": "Interior - Campinas",
        "motivo": "Entrega de equipamentos"
    },
    {
        "veiculo": veiculos[0],
        "motorista": motoristas[0],
        "data_hora_entrada": hoje - timedelta(days=1, hours=8, minutes=15),
        "km_entrada": Decimal("44950"),
        "data_hora_saida": hoje - timedelta(days=1, hours=12, minutes=30),
        "km_saida": Decimal("45000"),
        "destino": "Banco - Av. Paulista",
        "motivo": "Assuntos financeiros"
    },
]

for data in registros_finalizados:
    registro, created = RegistroPortaria.objects.get_or_create(
        veiculo=data["veiculo"],
        data_hora_entrada=data["data_hora_entrada"],
        defaults={
            **data,
            "tipo_movimento": "ENTRADA",
            "usuario_registro": user,
            "finalizado": True
        }
    )
    if created:
        print(f"✓ Registro finalizado criado: {registro.veiculo.placa} - {registro.data_hora_entrada.strftime('%d/%m/%Y')}")

# Criar registros pendentes (veículos que saíram mas não voltaram)
registros_pendentes = [
    {
        "veiculo": veiculos[1],
        "motorista": motoristas[1],
        "data_hora_entrada": hoje - timedelta(hours=3),
        "km_entrada": Decimal("31720"),
        "destino": "Cliente - Zona Norte",
        "motivo": "Visita técnica"
    },
    {
        "veiculo": veiculos[4],
        "motorista": motoristas[2],
        "data_hora_entrada": hoje - timedelta(hours=5, minutes=30),
        "km_entrada": Decimal("125000"),
        "destino": "Porto de Santos",
        "motivo": "Transporte de carga"
    },
]

for data in registros_pendentes:
    registro, created = RegistroPortaria.objects.get_or_create(
        veiculo=data["veiculo"],
        data_hora_entrada=data["data_hora_entrada"],
        defaults={
            **data,
            "tipo_movimento": "SAIDA",
            "usuario_registro": user,
            "finalizado": False
        }
    )
    if created:
        print(f"✓ Registro pendente criado: {registro.veiculo.placa} - Saiu às {registro.data_hora_entrada.strftime('%H:%M')}")

print("\n✅ Banco de dados populado com sucesso!")
print(f"\nResumo:")
print(f"- {Motorista.objects.count()} motoristas")
print(f"- {Veiculo.objects.count()} veículos")
print(f"- {RegistroPortaria.objects.count()} registros de portaria")
print(f"- {RegistroPortaria.objects.filter(finalizado=False).count()} veículos atualmente fora")

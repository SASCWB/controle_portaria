# Sistema de Controle de Portaria

Sistema completo para gerenciamento de entradas e saídas de veículos da empresa, desenvolvido em Python/Django com interface responsiva.

## 🚀 Funcionalidades

### Gestão de Veículos
- Cadastro completo de veículos (placa, marca, modelo, ano, tipo, cor)
- Controle de KM atual de cada veículo
- Status ativo/inativo
- Observações e anotações

### Gestão de Motoristas
- Cadastro de motoristas (nome, CPF, telefone, e-mail)
- Controle de status ativo/inativo
- Histórico de viagens

### Registro de Portaria
- **Registro de Saída**: Captura veículo, motorista, data/hora, KM, destino e motivo
- **Registro de Entrada**: Captura data/hora de retorno e KM de chegada
- Cálculo automático de KM rodado
- Cálculo automático de tempo fora
- Atualização automática do KM atual do veículo

### Dashboard
- Visão geral com estatísticas em tempo real
- Total de veículos e motoristas ativos
- Veículos atualmente fora da empresa
- KM total rodado no mês
- Registros recentes
- Ação rápida para registrar entrada de veículos

### Relatórios
- Filtros avançados por:
  - Período (data início e fim)
  - Veículo específico
  - Motorista específico
  - Status (finalizado/pendente)
- Estatísticas do período filtrado
- **Exportação para Excel** (.xlsx)
- **Exportação para PDF** com formatação profissional

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3.11 + Django 5.2.8
- **Frontend**: HTML5, CSS3, Bootstrap 5.3
- **Banco de Dados**: SQLite3 (pode ser migrado para PostgreSQL/MySQL)
- **Bibliotecas**:
  - `openpyxl`: Geração de arquivos Excel
  - `reportlab`: Geração de arquivos PDF
  - `pillow`: Manipulação de imagens

## 📦 Instalação

### Pré-requisitos
- Python 3.11 ou superior
- pip (gerenciador de pacotes Python)

### Passo a Passo

1. **Clone ou extraia o projeto**
```bash
cd /home/ubuntu/controle_portaria
```

2. **Ative o ambiente virtual**
```bash
source venv/bin/activate
```

3. **Instale as dependências** (já instaladas)
```bash
pip install django pillow reportlab openpyxl
```

4. **Execute as migrações** (já executadas)
```bash
python manage.py migrate
```

5. **Crie um superusuário** (já criado)
```bash
python manage.py createsuperuser
```

6. **Inicie o servidor**
```bash
python manage.py runserver 0.0.0.0:8000
```

7. **Acesse o sistema**
- URL: `http://localhost:8000`
- Usuário padrão: `admin`
- Senha padrão: `admin123`

## 📱 Interface Responsiva

O sistema foi desenvolvido com **Bootstrap 5** e é totalmente responsivo, funcionando perfeitamente em:
- 💻 Desktops
- 📱 Tablets
- 📱 Smartphones

## 🎨 Recursos Visuais

- **Design Moderno**: Interface limpa e profissional
- **Cores Corporativas**: Esquema de cores azul (#366092) e gradientes
- **Ícones**: Bootstrap Icons para melhor experiência visual
- **Feedback Visual**: Mensagens de sucesso, erro e avisos
- **Cards Estatísticos**: Dashboard com informações em destaque
- **Tabelas Responsivas**: Visualização otimizada de dados

## 📊 Estrutura do Projeto

```
controle_portaria/
├── portaria/                    # App principal
│   ├── models.py               # Modelos (Motorista, Veiculo, RegistroPortaria)
│   ├── views.py                # Views e lógica de negócio
│   ├── forms.py                # Formulários
│   ├── urls.py                 # URLs do app
│   ├── admin.py                # Configuração do Django Admin
│   └── templates/              # Templates HTML
│       └── portaria/
│           ├── base.html       # Template base
│           ├── login.html      # Página de login
│           ├── dashboard.html  # Dashboard principal
│           ├── veiculo_*.html  # Templates de veículos
│           ├── motorista_*.html # Templates de motoristas
│           ├── registro_*.html # Templates de registros
│           └── relatorios.html # Página de relatórios
├── portaria_project/           # Configurações do projeto
│   ├── settings.py            # Configurações Django
│   ├── urls.py                # URLs principais
│   └── wsgi.py                # WSGI para deploy
├── manage.py                   # Script de gerenciamento Django
├── db.sqlite3                  # Banco de dados SQLite
├── popular_dados.py            # Script para popular dados de exemplo
└── README.md                   # Esta documentação
```

## 🔐 Segurança

- Sistema de autenticação integrado do Django
- Login obrigatório para todas as páginas (exceto login)
- Proteção CSRF em todos os formulários
- Senhas criptografadas com PBKDF2

## 📈 Dados de Exemplo

O sistema já vem com dados de exemplo pré-carregados:
- 4 motoristas cadastrados
- 5 veículos cadastrados
- 7 registros de portaria (5 finalizados, 2 pendentes)

Para limpar e recriar os dados:
```bash
python manage.py flush
python popular_dados.py
```

## 🎯 Casos de Uso

### Fluxo de Saída de Veículo
1. Porteiro acessa "Registrar Saída"
2. Seleciona veículo e motorista
3. Informa data/hora, KM atual, destino e motivo
4. Sistema registra a saída

### Fluxo de Entrada de Veículo
1. Porteiro acessa Dashboard ou Registros
2. Clica em "Registrar Entrada" no veículo que retornou
3. Informa data/hora de retorno e KM atual
4. Sistema calcula automaticamente:
   - KM rodado
   - Tempo fora
   - Atualiza KM atual do veículo

### Geração de Relatórios
1. Acessa menu "Relatórios"
2. Aplica filtros desejados (período, veículo, motorista, status)
3. Visualiza estatísticas e tabela de resultados
4. Exporta para Excel ou PDF conforme necessidade

## 🔧 Configurações Importantes

### Fuso Horário
O sistema está configurado para **America/Sao_Paulo** (GMT-3).
Para alterar, edite `settings.py`:
```python
TIME_ZONE = 'America/Sao_Paulo'
```

### Idioma
Sistema configurado em **Português Brasileiro**.
```python
LANGUAGE_CODE = 'pt-br'
```

### Banco de Dados
Por padrão usa SQLite3. Para produção, recomenda-se PostgreSQL:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'portaria_db',
        'USER': 'seu_usuario',
        'PASSWORD': 'sua_senha',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 📝 Administração Django

Acesse o painel administrativo em: `http://localhost:8000/admin/`

Funcionalidades do Admin:
- Gerenciamento completo de motoristas, veículos e registros
- Filtros e busca avançada
- Exportação de dados
- Histórico de alterações

## 🚀 Deploy em Produção

### Checklist para Produção

1. **Altere a SECRET_KEY** em `settings.py`
2. **Desative DEBUG**:
   ```python
   DEBUG = False
   ```
3. **Configure ALLOWED_HOSTS**:
   ```python
   ALLOWED_HOSTS = ['seudominio.com', 'www.seudominio.com']
   ```
4. **Configure arquivos estáticos**:
   ```bash
   python manage.py collectstatic
   ```
5. **Use servidor WSGI** (Gunicorn, uWSGI)
6. **Configure HTTPS** (Let's Encrypt)
7. **Use banco de dados robusto** (PostgreSQL)

### Exemplo com Gunicorn
```bash
pip install gunicorn
gunicorn portaria_project.wsgi:application --bind 0.0.0.0:8000
```

## 📞 Suporte

Para dúvidas ou problemas:
- Verifique os logs do Django
- Consulte a documentação oficial: https://docs.djangoproject.com/

## 📄 Licença

Este projeto foi desenvolvido para uso interno da empresa.

## ✨ Melhorias Futuras

- [ ] Notificações por e-mail/SMS
- [ ] Integração com API de rastreamento GPS
- [ ] Controle de manutenção de veículos
- [ ] Agendamento de uso de veículos
- [ ] Dashboard com gráficos interativos
- [ ] App mobile (Android/iOS)
- [ ] Controle de abastecimento
- [ ] Relatórios de custos operacionais

---

**Desenvolvido com Django e Bootstrap** 🚗💨

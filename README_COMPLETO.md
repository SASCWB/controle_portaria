# Sistema de Controle de Portaria Completo

Sistema integrado para gerenciamento completo de portaria, incluindo **controle de veículos** e **controle de pessoas**, desenvolvido em Python/Django com interface responsiva.

## 🚀 Funcionalidades Completas

### 📦 Controle de Veículos

#### Gestão de Veículos
- Cadastro completo (placa, marca, modelo, ano, tipo, cor, KM atual)
- Controle de status ativo/inativo
- Histórico completo de movimentações

#### Gestão de Motoristas
- Cadastro de motoristas/funcionários
- Controle de CPF, telefone, e-mail
- Status ativo/inativo

#### Registro de Portaria (Veículos)
- **Saída de Veículos**: Data/hora, KM, destino, motivo
- **Entrada de Veículos**: Data/hora de retorno, KM
- **Cálculos Automáticos**: KM rodado, tempo fora
- **Atualização Automática**: KM atual do veículo

#### Relatórios de Veículos
- Filtros por período, veículo, motorista, status
- Estatísticas de KM rodado
- Exportação Excel e PDF

### 👥 Controle de Pessoas (NOVO!)

#### Gestão de Visitantes
- **Cadastro Completo**: Nome, documento (RG/CPF/CNH), telefone, empresa
- **Tipos de Visitante**: Visitante, Prestador de Serviço, Fornecedor, Entregador
- **Foto**: Upload opcional de foto do visitante
- **Observações**: Campo para anotações importantes

#### Registro de Entrada/Saída de Pessoas
- **Tipos de Pessoa**: Funcionário ou Visitante
- **Entrada Completa**:
  - Data/hora de entrada
  - Pessoa/setor visitado
  - Motivo da visita
  - Autorizado por
  - Número de crachá/credencial entregue
  - Controle de materiais/equipamentos trazidos
  
- **Saída Completa**:
  - Data/hora de saída
  - Devolução de crachá
  - Controle de materiais/equipamentos levados
  - **Cálculo Automático**: Tempo de permanência

#### Relatórios de Pessoas
- Filtros por período, tipo de pessoa, visitante, status
- Estatísticas: Total de registros, visitantes, funcionários, pessoas dentro
- Exportação Excel e PDF
- Alertas de crachás não devolvidos

### 📊 Dashboard Integrado
- Estatísticas de veículos E pessoas
- Veículos atualmente fora
- Pessoas atualmente dentro da empresa
- KM total rodado no mês
- Registros recentes de ambos os sistemas
- Ações rápidas para registros

## 🎯 Casos de Uso - Controle de Pessoas

### Entrada de Visitante
1. Porteiro acessa "Registrar Entrada"
2. Seleciona "Visitante" como tipo
3. Escolhe o visitante (ou cadastra novo)
4. Informa data/hora, pessoa visitada, motivo
5. Registra autorização e entrega crachá
6. Se trouxe materiais, descreve os itens
7. Sistema registra entrada

### Saída de Visitante
1. Porteiro acessa "Controle de Pessoas"
2. Localiza visitante na lista (status "Dentro")
3. Clica em "Registrar Saída"
4. Informa data/hora de saída
5. Confirma devolução de crachá
6. Se levou materiais, descreve os itens
7. Sistema calcula tempo de permanência automaticamente

### Entrada de Funcionário
1. Porteiro acessa "Registrar Entrada"
2. Seleciona "Funcionário" como tipo
3. Escolhe o funcionário da lista
4. Informa data/hora de entrada
5. Sistema registra entrada

### Controle de Materiais
- **Na Entrada**: Registra equipamentos/materiais trazidos
- **Na Saída**: Registra equipamentos/materiais levados
- **Segurança**: Rastreabilidade completa de itens

### Controle de Crachás
- Registro do número do crachá entregue
- Alerta visual se crachá não foi devolvido
- Controle na saída com checkbox de devolução

## 📱 Estrutura do Menu

### Seção Veículos
- 🚗 **Veículos**: Gerenciar frota
- 👤 **Motoristas**: Gerenciar motoristas
- 📝 **Registros**: Entradas/saídas de veículos
- ➡️ **Registrar Saída**: Ação rápida

### Seção Pessoas (NOVA!)
- 👥 **Controle de Pessoas**: Registros de entrada/saída
- ➡️ **Registrar Entrada**: Ação rápida
- 🎫 **Visitantes**: Cadastro de visitantes

### Seção Relatórios
- 📊 **Relatórios Veículos**: Análise de veículos
- 📊 **Relatórios Pessoas**: Análise de pessoas

## 🛠️ Tecnologias

- **Backend**: Python 3.11 + Django 5.2.8
- **Frontend**: HTML5, CSS3, Bootstrap 5.3
- **Banco de Dados**: SQLite3
- **Bibliotecas**: openpyxl, reportlab, pillow

## 📦 Novos Models

### Visitante
```python
- nome: Nome completo
- documento: RG/CPF/CNH
- telefone: Contato
- empresa: Empresa do visitante
- tipo: Visitante, Prestador, Fornecedor, Entregador, Outro
- foto: Imagem (opcional)
- observacoes: Anotações
```

### RegistroPessoa
```python
- tipo_pessoa: Funcionário ou Visitante
- motorista: FK para Motorista (se funcionário)
- visitante: FK para Visitante (se visitante)
- data_hora_entrada: Entrada
- data_hora_saida: Saída
- tempo_permanencia: Calculado automaticamente
- pessoa_visitada: Quem foi visitado
- motivo: Motivo da visita
- autorizador: Quem autorizou
- trouxe_materiais: Boolean
- descricao_materiais: Descrição
- levou_materiais: Boolean
- descricao_materiais_saida: Descrição
- numero_cracha: Número do crachá
- cracha_devolvido: Boolean
- finalizado: Boolean
```

## 📊 Dados de Exemplo

O sistema agora inclui:

### Veículos
- 5 veículos cadastrados
- 7 registros de movimentação
- 2 veículos atualmente fora

### Pessoas
- 4 motoristas/funcionários
- 5 visitantes cadastrados
- 7 registros de pessoas
- 3 pessoas atualmente dentro da empresa

## 🔐 Acesso

- **Usuário**: `admin`
- **Senha**: `admin123`

## 🎨 Recursos Visuais

### Badges e Indicadores
- **Funcionário**: Badge azul
- **Visitante**: Badge azul claro
- **Dentro**: Badge amarelo (alerta)
- **Saiu**: Badge verde (finalizado)
- **Crachá não devolvido**: Ícone de alerta

### Cards Estatísticos
- Total de registros
- Total de visitantes
- Total de funcionários
- Pessoas dentro da empresa

## 📈 Relatórios de Pessoas

### Filtros Disponíveis
- **Período**: Data início e fim
- **Tipo**: Funcionários ou Visitantes
- **Visitante**: Específico
- **Status**: Finalizados ou Dentro da Empresa

### Exportações
- **Excel**: Tabela completa com todos os dados
- **PDF**: Relatório formatado para impressão

### Informações Exportadas
- Nome e documento
- Tipo de pessoa
- Data/hora entrada e saída
- Tempo de permanência
- Pessoa visitada
- Motivo
- Número de crachá
- Status

## 🔒 Segurança e Controle

### Rastreabilidade
- Todos os registros incluem usuário que fez o registro
- Data/hora de cada operação
- Histórico completo de movimentações

### Alertas
- Crachás não devolvidos
- Pessoas há muito tempo dentro
- Materiais não registrados na saída

### Validações
- Funcionário OU Visitante (não ambos)
- Data/hora de saída posterior à entrada
- Campos obrigatórios conforme tipo

## 🚀 Instalação

```bash
# Extrair projeto
unzip controle_portaria_completo.zip
cd controle_portaria

# Criar ambiente virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Executar migrações
python manage.py migrate

# Popular dados de exemplo
python popular_dados.py
python popular_pessoas.py

# Criar superusuário (se necessário)
python manage.py createsuperuser

# Iniciar servidor
python manage.py runserver
```

## 📝 Scripts Úteis

### Popular Dados de Veículos
```bash
python popular_dados.py
```

### Popular Dados de Pessoas
```bash
python popular_pessoas.py
```

### Limpar Banco e Recriar
```bash
python manage.py flush
python manage.py migrate
python popular_dados.py
python popular_pessoas.py
```

## ✨ Diferenciais do Sistema

### Integração Total
- Sistema único para veículos E pessoas
- Dashboard consolidado
- Relatórios separados mas integrados

### Controle Completo
- Entrada e saída de tudo que passa pela portaria
- Rastreabilidade total
- Histórico completo

### Facilidade de Uso
- Interface intuitiva
- Ações rápidas
- Alertas visuais
- Responsivo (mobile-friendly)

### Segurança
- Controle de crachás
- Controle de materiais
- Registro de autorizações
- Auditoria completa

## 🎯 Benefícios

1. **Segurança**: Controle total de quem entra e sai
2. **Rastreabilidade**: Histórico completo de movimentações
3. **Eficiência**: Processos rápidos e automatizados
4. **Conformidade**: Atende requisitos de segurança empresarial
5. **Relatórios**: Análises detalhadas para gestão
6. **Integração**: Sistema único para toda a portaria

## 📞 Suporte

Para dúvidas sobre o sistema, consulte:
- README.md (documentação original)
- INICIO_RAPIDO.md (guia rápido)
- README_COMPLETO.md (este arquivo)

---

**Sistema Completo de Controle de Portaria** 🚗👥✨

*Controle total de veículos e pessoas em um único sistema integrado!*

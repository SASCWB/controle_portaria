# 🚀 Guia de Início Rápido - Controle de Portaria

## Acesso Imediato

### 1. Credenciais de Acesso
- **Usuário**: `admin`
- **Senha**: `admin123`

### 2. URL do Sistema
- **Local**: http://localhost:8000
- **Servidor Ativo**: https://8000-ifbkyhyltg99au6dms0xl-85e3e581.manusvm.computer

## 📋 Primeiros Passos

### Passo 1: Fazer Login
1. Acesse a URL do sistema
2. Digite o usuário e senha
3. Clique em "Entrar"

### Passo 2: Explorar o Dashboard
O dashboard mostra:
- Total de veículos e motoristas ativos
- Veículos atualmente fora
- KM rodados no mês
- Registros recentes
- Veículos que precisam ter entrada registrada

### Passo 3: Registrar uma Saída
1. Clique em "Registrar Saída" (botão azul no topo)
2. Selecione o veículo
3. Selecione o motorista
4. Informe data/hora da saída
5. Informe o KM atual do veículo
6. Digite o destino
7. Adicione observações (opcional)
8. Clique em "Registrar Saída"

### Passo 4: Registrar uma Entrada
1. No Dashboard, localize o veículo na seção "Veículos Atualmente Fora"
2. Clique em "Registrar Entrada"
3. Informe data/hora do retorno
4. Informe o KM atual
5. Clique em "Registrar Entrada"
6. O sistema calculará automaticamente o KM rodado!

### Passo 5: Gerar Relatórios
1. Acesse o menu "Relatórios"
2. Aplique filtros (período, veículo, motorista)
3. Clique em "Filtrar"
4. Visualize as estatísticas
5. Exporte para Excel ou PDF

## 🎯 Funcionalidades Principais

### Menu Lateral
- **Dashboard**: Visão geral do sistema
- **Registros**: Lista completa de entradas/saídas
- **Registrar Saída**: Formulário rápido de saída
- **Veículos**: Gerenciar frota
- **Motoristas**: Gerenciar motoristas
- **Relatórios**: Análises e exportações

### Atalhos Rápidos
- **Dashboard → Registrar Saída**: Botão azul no topo direito
- **Dashboard → Registrar Entrada**: Botão verde na tabela de veículos fora
- **Qualquer página → Sair**: Menu do usuário (canto superior direito)

## 📊 Dados de Exemplo

O sistema já possui dados de exemplo:

### Motoristas
- João Silva
- Maria Santos
- Pedro Oliveira
- Ana Costa

### Veículos
- ABC-1234 (Volkswagen Gol)
- DEF-5678 (Chevrolet Onix)
- GHI-9012 (Honda HR-V)
- JKL-3456 (Fiat Ducato)
- MNO-7890 (Ford Cargo 816)

### Registros
- 5 registros finalizados (com entrada e saída)
- 2 registros pendentes (veículos ainda fora)

## 🔧 Comandos Úteis

### Iniciar o Servidor
```bash
cd /home/ubuntu/controle_portaria
source venv/bin/activate
python manage.py runserver 0.0.0.0:8000
```

### Parar o Servidor
Pressione `CTRL + C` no terminal

### Popular Novos Dados de Exemplo
```bash
cd /home/ubuntu/controle_portaria
source venv/bin/activate
python popular_dados.py
```

### Criar Novo Usuário
```bash
python manage.py createsuperuser
```

### Acessar Admin Django
URL: http://localhost:8000/admin/
Use as mesmas credenciais (admin/admin123)

## ⚠️ Dicas Importantes

1. **KM de Entrada deve ser maior que KM de Saída**
   - O sistema calcula: KM Rodado = KM Entrada - KM Saída

2. **Data/Hora de Entrada deve ser anterior à Data/Hora de Saída**
   - O sistema calcula o tempo que o veículo ficou fora

3. **Veículos e Motoristas Inativos**
   - Não aparecem nos formulários de registro
   - Para reativar, edite o cadastro e marque "Ativo"

4. **Exportação de Relatórios**
   - Excel: Melhor para análise de dados
   - PDF: Melhor para impressão e arquivamento

5. **Filtros de Relatório**
   - Deixe em branco para ver todos os registros
   - Combine filtros para análises específicas

## 🎨 Interface Responsiva

O sistema funciona em:
- 💻 Computadores (melhor experiência)
- 📱 Tablets (interface adaptada)
- 📱 Celulares (menu hambúrguer)

## 📞 Precisa de Ajuda?

Consulte o arquivo **README.md** para documentação completa.

---

**Pronto para usar!** 🚗✨

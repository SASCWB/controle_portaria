from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.db.models import Q, Sum, Count
from django.http import HttpResponse
from datetime import datetime, timedelta
from .models import Motorista, Veiculo, RegistroPortaria, Visitante, RegistroPessoa
from .forms import MotoristaForm, VeiculoForm, RegistroSaidaForm, RegistroEntradaForm, RelatorioFiltroForm, LoginForm
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from io import BytesIO


# Views de autenticação
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Bem-vindo, {user.first_name} {user.last_name}!')
                return redirect('dashboard')
    else:
        form = LoginForm()
    
    return render(request, 'portaria/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'Você saiu do sistema.')
    return redirect('login')


# Dashboard
@login_required
def dashboard(request):
    # Estatísticas de veículos
    total_veiculos = Veiculo.objects.filter(ativo=True).count()
    total_motoristas = Motorista.objects.filter(ativo=True).count()
    veiculos_fora = RegistroPortaria.objects.filter(finalizado=False).count()
    
    # Estatísticas de pessoas
    total_visitantes = Visitante.objects.count()
    pessoas_dentro = RegistroPessoa.objects.filter(finalizado=False).count()
    
    # Registros recentes de veículos
    registros_recentes = RegistroPortaria.objects.all()[:10]
    
    # Veículos atualmente fora
    veiculos_em_uso = RegistroPortaria.objects.filter(finalizado=False)
    
    # Pessoas atualmente dentro
    pessoas_em_empresa = RegistroPessoa.objects.filter(finalizado=False).select_related('motorista', 'visitante')
    
    # KM total rodado no mês atual
    hoje = datetime.now()
    inicio_mes = hoje.replace(day=1)
    km_mes = RegistroPortaria.objects.filter(
        data_registro__gte=inicio_mes,
        finalizado=True
    ).aggregate(total=Sum('km_rodado'))['total'] or 0
    
    context = {
        'total_veiculos': total_veiculos,
        'total_motoristas': total_motoristas,
        'veiculos_fora': veiculos_fora,
        'registros_recentes': registros_recentes,
        'veiculos_em_uso': veiculos_em_uso,
        'km_mes': km_mes,
        'total_visitantes': total_visitantes,
        'pessoas_dentro': pessoas_dentro,
        'pessoas_em_empresa': pessoas_em_empresa,
    }
    
    return render(request, 'portaria/dashboard.html', context)


# Views de Motoristas
@login_required
def motorista_list(request):
    motoristas = Motorista.objects.all()
    return render(request, 'portaria/motorista_list.html', {'motoristas': motoristas})


@login_required
def motorista_create(request):
    if request.method == 'POST':
        form = MotoristaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Motorista cadastrado com sucesso!')
            return redirect('motorista_list')
    else:
        form = MotoristaForm()
    
    return render(request, 'portaria/motorista_form.html', {'form': form, 'title': 'Cadastrar Motorista'})


@login_required
def motorista_edit(request, pk):
    motorista = get_object_or_404(Motorista, pk=pk)
    if request.method == 'POST':
        form = MotoristaForm(request.POST, instance=motorista)
        if form.is_valid():
            form.save()
            messages.success(request, 'Motorista atualizado com sucesso!')
            return redirect('motorista_list')
    else:
        form = MotoristaForm(instance=motorista)
    
    return render(request, 'portaria/motorista_form.html', {'form': form, 'title': 'Editar Motorista'})


@login_required
def motorista_delete(request, pk):
    motorista = get_object_or_404(Motorista, pk=pk)
    if request.method == 'POST':
        motorista.delete()
        messages.success(request, 'Motorista excluído com sucesso!')
        return redirect('motorista_list')
    
    return render(request, 'portaria/motorista_confirm_delete.html', {'motorista': motorista})


# Views de Veículos
@login_required
def veiculo_list(request):
    veiculos = Veiculo.objects.all()
    return render(request, 'portaria/veiculo_list.html', {'veiculos': veiculos})


@login_required
def veiculo_create(request):
    if request.method == 'POST':
        form = VeiculoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Veículo cadastrado com sucesso!')
            return redirect('veiculo_list')
    else:
        form = VeiculoForm()
    
    return render(request, 'portaria/veiculo_form.html', {'form': form, 'title': 'Cadastrar Veículo'})


@login_required
def veiculo_edit(request, pk):
    veiculo = get_object_or_404(Veiculo, pk=pk)
    if request.method == 'POST':
        form = VeiculoForm(request.POST, instance=veiculo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Veículo atualizado com sucesso!')
            return redirect('veiculo_list')
    else:
        form = VeiculoForm(instance=veiculo)
    
    return render(request, 'portaria/veiculo_form.html', {'form': form, 'title': 'Editar Veículo'})


@login_required
def veiculo_delete(request, pk):
    veiculo = get_object_or_404(Veiculo, pk=pk)
    if request.method == 'POST':
        veiculo.delete()
        messages.success(request, 'Veículo excluído com sucesso!')
        return redirect('veiculo_list')
    
    return render(request, 'portaria/veiculo_confirm_delete.html', {'veiculo': veiculo})


# Views de Registros de Portaria
@login_required
def registro_list(request):
    registros = RegistroPortaria.objects.all()
    return render(request, 'portaria/registro_list.html', {'registros': registros})


@login_required
def registro_saida(request):
    """Registra a saída de um veículo"""
    if request.method == 'POST':
        form = RegistroSaidaForm(request.POST)
        if form.is_valid():
            registro = form.save(commit=False)
            registro.tipo_movimento = 'SAIDA'
            registro.usuario_registro = request.user
            registro.save()
            messages.success(request, f'Saída registrada: {registro.veiculo.placa}')
            return redirect('registro_list')
    else:
        form = RegistroSaidaForm()
    
    return render(request, 'portaria/registro_saida_form.html', {'form': form})


@login_required
def registro_entrada(request, pk):
    """Registra a entrada (retorno) de um veículo"""
    registro = get_object_or_404(RegistroPortaria, pk=pk)
    
    if registro.finalizado:
        messages.warning(request, 'Este registro já foi finalizado.')
        return redirect('registro_list')
    
    if request.method == 'POST':
        form = RegistroEntradaForm(request.POST, instance=registro)
        if form.is_valid():
            registro = form.save(commit=False)
            registro.tipo_movimento = 'ENTRADA'
            registro.save()
            messages.success(request, f'Entrada registrada: {registro.veiculo.placa}')
            return redirect('registro_list')
    else:
        form = RegistroEntradaForm(instance=registro)
    
    context = {
        'form': form,
        'registro': registro,
    }
    
    return render(request, 'portaria/registro_entrada_form.html', context)


# Views de Relatórios
@login_required
def relatorios(request):
    form = RelatorioFiltroForm(request.GET or None)
    registros = RegistroPortaria.objects.all()
    
    # Aplicar filtros
    if form.is_valid():
        data_inicio = form.cleaned_data.get('data_inicio')
        data_fim = form.cleaned_data.get('data_fim')
        veiculo = form.cleaned_data.get('veiculo')
        motorista = form.cleaned_data.get('motorista')
        finalizado = form.cleaned_data.get('finalizado')
        
        if data_inicio:
            registros = registros.filter(data_registro__gte=data_inicio)
        if data_fim:
            registros = registros.filter(data_registro__lte=data_fim)
        if veiculo:
            registros = registros.filter(veiculo=veiculo)
        if motorista:
            registros = registros.filter(motorista=motorista)
        if finalizado:
            registros = registros.filter(finalizado=(finalizado == 'True'))
    
    # Estatísticas
    total_registros = registros.count()
    total_km = registros.filter(finalizado=True).aggregate(total=Sum('km_rodado'))['total'] or 0
    
    context = {
        'form': form,
        'registros': registros,
        'total_registros': total_registros,
        'total_km': total_km,
    }
    
    return render(request, 'portaria/relatorios.html', context)


@login_required
def exportar_excel(request):
    """Exporta relatório para Excel"""
    form = RelatorioFiltroForm(request.GET or None)
    registros = RegistroPortaria.objects.all()
    
    # Aplicar os mesmos filtros
    if form.is_valid():
        data_inicio = form.cleaned_data.get('data_inicio')
        data_fim = form.cleaned_data.get('data_fim')
        veiculo = form.cleaned_data.get('veiculo')
        motorista = form.cleaned_data.get('motorista')
        finalizado = form.cleaned_data.get('finalizado')
        
        if data_inicio:
            registros = registros.filter(data_registro__gte=data_inicio)
        if data_fim:
            registros = registros.filter(data_registro__lte=data_fim)
        if veiculo:
            registros = registros.filter(veiculo=veiculo)
        if motorista:
            registros = registros.filter(motorista=motorista)
        if finalizado:
            registros = registros.filter(finalizado=(finalizado == 'True'))
    
    # Criar workbook
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Relatório de Portaria"
    
    # Cabeçalhos
    headers = ['Veículo', 'Motorista', 'Data/Hora Saída', 'KM Saída', 'Data/Hora Entrada', 'KM Entrada', 'KM Rodado', 'Destino', 'Status']
    ws.append(headers)
    
    # Estilizar cabeçalho
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Adicionar dados
    for registro in registros:
        ws.append([
            str(registro.veiculo.placa),
            str(registro.motorista.nome),
            registro.data_hora_entrada.strftime('%d/%m/%Y %H:%M') if registro.data_hora_entrada else '-',
            float(registro.km_entrada) if registro.km_entrada else 0,
            registro.data_hora_saida.strftime('%d/%m/%Y %H:%M') if registro.data_hora_saida else '-',
            float(registro.km_saida) if registro.km_saida else 0,
            float(registro.km_rodado) if registro.km_rodado else 0,
            registro.destino or '-',
            'Finalizado' if registro.finalizado else 'Pendente',
        ])
    
    # Ajustar largura das colunas
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(cell.value)
            except:
                pass
        adjusted_width = (max_length + 2)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Preparar resposta
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename=relatorio_portaria_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
    
    wb.save(response)
    return response


@login_required
def exportar_pdf(request):
    """Exporta relatório para PDF"""
    form = RelatorioFiltroForm(request.GET or None)
    registros = RegistroPortaria.objects.all()
    
    # Aplicar os mesmos filtros
    if form.is_valid():
        data_inicio = form.cleaned_data.get('data_inicio')
        data_fim = form.cleaned_data.get('data_fim')
        veiculo = form.cleaned_data.get('veiculo')
        motorista = form.cleaned_data.get('motorista')
        finalizado = form.cleaned_data.get('finalizado')
        
        if data_inicio:
            registros = registros.filter(data_registro__gte=data_inicio)
        if data_fim:
            registros = registros.filter(data_registro__lte=data_fim)
        if veiculo:
            registros = registros.filter(veiculo=veiculo)
        if motorista:
            registros = registros.filter(motorista=motorista)
        if finalizado:
            registros = registros.filter(finalizado=(finalizado == 'True'))
    
    # Criar PDF
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=landscape(A4))
    elements = []
    
    # Estilos
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#366092'),
        spaceAfter=30,
        alignment=1
    )
    
    # Título
    title = Paragraph("Relatório de Controle de Portaria", title_style)
    elements.append(title)
    elements.append(Spacer(1, 12))
    
    # Dados da tabela
    data = [['Veículo', 'Motorista', 'Saída', 'KM Saída', 'Entrada', 'KM Entrada', 'KM Rodado', 'Status']]
    
    for registro in registros:
        data.append([
            registro.veiculo.placa,
            registro.motorista.nome[:20],
            registro.data_hora_entrada.strftime('%d/%m/%y %H:%M') if registro.data_hora_entrada else '-',
            f"{registro.km_entrada:.1f}" if registro.km_entrada else '-',
            registro.data_hora_saida.strftime('%d/%m/%y %H:%M') if registro.data_hora_saida else '-',
            f"{registro.km_saida:.1f}" if registro.km_saida else '-',
            f"{registro.km_rodado:.1f}" if registro.km_rodado else '-',
            'OK' if registro.finalizado else 'Pend.',
        ])
    
    # Criar tabela
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#366092')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
    ]))
    
    elements.append(table)
    
    # Construir PDF
    doc.build(elements)
    
    # Preparar resposta
    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename=relatorio_portaria_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf'
    
    return response


from .models import Visitante, RegistroPessoa
from .forms import VisitanteForm, RegistroPessoaEntradaForm, RegistroPessoaSaidaForm, RelatorioPessoasFiltroForm


# Views de Visitantes
@login_required
def visitante_list(request):
    visitantes = Visitante.objects.all()
    return render(request, 'portaria/visitante_list.html', {'visitantes': visitantes})


@login_required
def visitante_create(request):
    if request.method == 'POST':
        form = VisitanteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Visitante cadastrado com sucesso!')
            return redirect('visitante_list')
    else:
        form = VisitanteForm()
    
    return render(request, 'portaria/visitante_form.html', {'form': form, 'title': 'Cadastrar Visitante'})


@login_required
def visitante_edit(request, pk):
    visitante = get_object_or_404(Visitante, pk=pk)
    if request.method == 'POST':
        form = VisitanteForm(request.POST, request.FILES, instance=visitante)
        if form.is_valid():
            form.save()
            messages.success(request, 'Visitante atualizado com sucesso!')
            return redirect('visitante_list')
    else:
        form = VisitanteForm(instance=visitante)
    
    return render(request, 'portaria/visitante_form.html', {'form': form, 'title': 'Editar Visitante'})


@login_required
def visitante_delete(request, pk):
    visitante = get_object_or_404(Visitante, pk=pk)
    if request.method == 'POST':
        visitante.delete()
        messages.success(request, 'Visitante excluído com sucesso!')
        return redirect('visitante_list')
    
    return render(request, 'portaria/visitante_confirm_delete.html', {'visitante': visitante})


# Views de Registro de Pessoas
@login_required
def registro_pessoa_list(request):
    registros = RegistroPessoa.objects.all()
    return render(request, 'portaria/registro_pessoa_list.html', {'registros': registros})


@login_required
def registro_pessoa_entrada(request):
    """Registra a entrada de uma pessoa"""
    if request.method == 'POST':
        form = RegistroPessoaEntradaForm(request.POST)
        if form.is_valid():
            registro = form.save(commit=False)
            registro.usuario_registro = request.user
            
            # Validação: deve ter motorista OU visitante
            if registro.tipo_pessoa == 'FUNCIONARIO' and not registro.motorista:
                messages.error(request, 'Selecione um funcionário!')
                return render(request, 'portaria/registro_pessoa_entrada_form.html', {'form': form})
            
            if registro.tipo_pessoa == 'VISITANTE' and not registro.visitante:
                messages.error(request, 'Selecione um visitante!')
                return render(request, 'portaria/registro_pessoa_entrada_form.html', {'form': form})
            
            # Limpar campo não usado
            if registro.tipo_pessoa == 'FUNCIONARIO':
                registro.visitante = None
            else:
                registro.motorista = None
            
            registro.save()
            nome = registro.get_nome_pessoa()
            messages.success(request, f'Entrada registrada: {nome}')
            return redirect('registro_pessoa_list')
    else:
        form = RegistroPessoaEntradaForm()
    
    return render(request, 'portaria/registro_pessoa_entrada_form.html', {'form': form})


@login_required
def registro_pessoa_saida(request, pk):
    """Registra a saída de uma pessoa"""
    registro = get_object_or_404(RegistroPessoa, pk=pk)
    
    if registro.finalizado:
        messages.warning(request, 'Este registro já foi finalizado.')
        return redirect('registro_pessoa_list')
    
    if request.method == 'POST':
        form = RegistroPessoaSaidaForm(request.POST, instance=registro)
        if form.is_valid():
            registro = form.save()
            nome = registro.get_nome_pessoa()
            messages.success(request, f'Saída registrada: {nome}')
            return redirect('registro_pessoa_list')
    else:
        form = RegistroPessoaSaidaForm(instance=registro)
    
    context = {
        'form': form,
        'registro': registro,
    }
    
    return render(request, 'portaria/registro_pessoa_saida_form.html', context)


# Relatórios de Pessoas
@login_required
def relatorios_pessoas(request):
    form = RelatorioPessoasFiltroForm(request.GET or None)
    registros = RegistroPessoa.objects.all()
    
    # Aplicar filtros
    if form.is_valid():
        data_inicio = form.cleaned_data.get('data_inicio')
        data_fim = form.cleaned_data.get('data_fim')
        tipo_pessoa = form.cleaned_data.get('tipo_pessoa')
        visitante = form.cleaned_data.get('visitante')
        finalizado = form.cleaned_data.get('finalizado')
        
        if data_inicio:
            registros = registros.filter(data_registro__gte=data_inicio)
        if data_fim:
            registros = registros.filter(data_registro__lte=data_fim)
        if tipo_pessoa:
            registros = registros.filter(tipo_pessoa=tipo_pessoa)
        if visitante:
            registros = registros.filter(visitante=visitante)
        if finalizado:
            registros = registros.filter(finalizado=(finalizado == 'True'))
    
    # Estatísticas
    total_registros = registros.count()
    total_visitantes = registros.filter(tipo_pessoa='VISITANTE').count()
    total_funcionarios = registros.filter(tipo_pessoa='FUNCIONARIO').count()
    pessoas_dentro = registros.filter(finalizado=False).count()
    
    context = {
        'form': form,
        'registros': registros,
        'total_registros': total_registros,
        'total_visitantes': total_visitantes,
        'total_funcionarios': total_funcionarios,
        'pessoas_dentro': pessoas_dentro,
    }
    
    return render(request, 'portaria/relatorios_pessoas.html', context)


@login_required
def exportar_pessoas_excel(request):
    """Exporta relatório de pessoas para Excel"""
    form = RelatorioPessoasFiltroForm(request.GET or None)
    registros = RegistroPessoa.objects.all()
    
    # Aplicar os mesmos filtros
    if form.is_valid():
        data_inicio = form.cleaned_data.get('data_inicio')
        data_fim = form.cleaned_data.get('data_fim')
        tipo_pessoa = form.cleaned_data.get('tipo_pessoa')
        visitante = form.cleaned_data.get('visitante')
        finalizado = form.cleaned_data.get('finalizado')
        
        if data_inicio:
            registros = registros.filter(data_registro__gte=data_inicio)
        if data_fim:
            registros = registros.filter(data_registro__lte=data_fim)
        if tipo_pessoa:
            registros = registros.filter(tipo_pessoa=tipo_pessoa)
        if visitante:
            registros = registros.filter(visitante=visitante)
        if finalizado:
            registros = registros.filter(finalizado=(finalizado == 'True'))
    
    # Criar workbook
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Relatório de Pessoas"
    
    # Cabeçalhos
    headers = ['Nome', 'Documento', 'Tipo', 'Entrada', 'Saída', 'Tempo', 'Visitou', 'Motivo', 'Crachá', 'Status']
    ws.append(headers)
    
    # Estilizar cabeçalho
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Adicionar dados
    for registro in registros:
        tempo_str = str(registro.tempo_permanencia).split('.')[0] if registro.tempo_permanencia else '-'
        
        ws.append([
            registro.get_nome_pessoa(),
            registro.get_documento_pessoa(),
            registro.get_tipo_pessoa_display(),
            registro.data_hora_entrada.strftime('%d/%m/%Y %H:%M'),
            registro.data_hora_saida.strftime('%d/%m/%Y %H:%M') if registro.data_hora_saida else '-',
            tempo_str,
            registro.pessoa_visitada or '-',
            registro.motivo[:50] if registro.motivo else '-',
            registro.numero_cracha or '-',
            'Finalizado' if registro.finalizado else 'Dentro',
        ])
    
    # Ajustar largura das colunas
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(cell.value)
            except:
                pass
        adjusted_width = min((max_length + 2), 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Preparar resposta
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename=relatorio_pessoas_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
    
    wb.save(response)
    return response


@login_required
def exportar_pessoas_pdf(request):
    """Exporta relatório de pessoas para PDF"""
    form = RelatorioPessoasFiltroForm(request.GET or None)
    registros = RegistroPessoa.objects.all()
    
    # Aplicar os mesmos filtros
    if form.is_valid():
        data_inicio = form.cleaned_data.get('data_inicio')
        data_fim = form.cleaned_data.get('data_fim')
        tipo_pessoa = form.cleaned_data.get('tipo_pessoa')
        visitante = form.cleaned_data.get('visitante')
        finalizado = form.cleaned_data.get('finalizado')
        
        if data_inicio:
            registros = registros.filter(data_registro__gte=data_inicio)
        if data_fim:
            registros = registros.filter(data_registro__lte=data_fim)
        if tipo_pessoa:
            registros = registros.filter(tipo_pessoa=tipo_pessoa)
        if visitante:
            registros = registros.filter(visitante=visitante)
        if finalizado:
            registros = registros.filter(finalizado=(finalizado == 'True'))
    
    # Criar PDF
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=landscape(A4))
    elements = []
    
    # Estilos
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#366092'),
        spaceAfter=30,
        alignment=1
    )
    
    # Título
    title = Paragraph("Relatório de Controle de Pessoas", title_style)
    elements.append(title)
    elements.append(Spacer(1, 12))
    
    # Dados da tabela
    data = [['Nome', 'Tipo', 'Entrada', 'Saída', 'Tempo', 'Visitou', 'Status']]
    
    for registro in registros:
        tempo_str = str(registro.tempo_permanencia).split('.')[0] if registro.tempo_permanencia else '-'
        
        data.append([
            registro.get_nome_pessoa()[:25],
            registro.get_tipo_pessoa_display()[:10],
            registro.data_hora_entrada.strftime('%d/%m %H:%M'),
            registro.data_hora_saida.strftime('%d/%m %H:%M') if registro.data_hora_saida else '-',
            tempo_str[:8],
            registro.pessoa_visitada[:20] if registro.pessoa_visitada else '-',
            'OK' if registro.finalizado else 'Dentro',
        ])
    
    # Criar tabela
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#366092')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
    ]))
    
    elements.append(table)
    
    # Construir PDF
    doc.build(elements)
    
    # Preparar resposta
    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename=relatorio_pessoas_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf'
    
    return response

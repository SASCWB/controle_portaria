from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Q
from portaria.models import LogAcao

@login_required
def pagina_logs(request):
    busca = request.GET.get("busca", "")
    usuario = request.GET.get("usuario", "")
    acao = request.GET.get("acao", "")
    
    logs = LogAcao.objects.all()

    # Filtro por busca
    if busca:
        logs = logs.filter(
            Q(acao__icontains=busca) |
            Q(detalhes__icontains=busca) |
            Q(ip__icontains=busca)
        )

    # Filtro por usuário
    if usuario:
        logs = logs.filter(usuario__username=usuario)

    # Filtro por ação
    if acao:
        logs = logs.filter(acao__icontains=acao)

    # Paginação
    paginator = Paginator(logs, 50)  # 50 registros por página
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    # Lista de usuários existentes
    usuarios = LogAcao.objects.exclude(usuario=None).values_list("usuario__username", flat=True).distinct()

    return render(request, "logs/pagina_logs.html", {
        "page_obj": page_obj,
        "usuarios": usuarios,
        "busca": busca,
        "usuario_filtro": usuario,
        "acao_filtro": acao,
    })

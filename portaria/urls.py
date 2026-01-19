from django.urls import path
from . import views

urlpatterns = [
    # Autenticação
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Motoristas
    path('motoristas/', views.motorista_list, name='motorista_list'),
    path('motoristas/novo/', views.motorista_create, name='motorista_create'),
    path('motoristas/<int:pk>/editar/', views.motorista_edit, name='motorista_edit'),
    path('motoristas/<int:pk>/excluir/', views.motorista_delete, name='motorista_delete'),
    
    # Veículos
    path('veiculos/', views.veiculo_list, name='veiculo_list'),
    path('veiculos/novo/', views.veiculo_create, name='veiculo_create'),
    path('veiculos/<int:pk>/editar/', views.veiculo_edit, name='veiculo_edit'),
    path('veiculos/<int:pk>/excluir/', views.veiculo_delete, name='veiculo_delete'),
    
    # Registros de Portaria
    path('registros/', views.registro_list, name='registro_list'),
    path('registros/saida/', views.registro_saida, name='registro_saida'),
    path('registros/<int:pk>/entrada/', views.registro_entrada, name='registro_entrada'),
    
    # Relatórios
    path('relatorios/', views.relatorios, name='relatorios'),
    path('relatorios/exportar-excel/', views.exportar_excel, name='exportar_excel'),
    path('relatorios/exportar-pdf/', views.exportar_pdf, name='exportar_pdf'),
    
    # Visitantes
    path('visitantes/', views.visitante_list, name='visitante_list'),
    path('visitantes/novo/', views.visitante_create, name='visitante_create'),
    path('visitantes/<int:pk>/editar/', views.visitante_edit, name='visitante_edit'),
    path('visitantes/<int:pk>/excluir/', views.visitante_delete, name='visitante_delete'),
    
    # Registros de Pessoas
    path('pessoas/', views.registro_pessoa_list, name='registro_pessoa_list'),
    path('pessoas/entrada/', views.registro_pessoa_entrada, name='registro_pessoa_entrada'),
    path('pessoas/<int:pk>/saida/', views.registro_pessoa_saida, name='registro_pessoa_saida'),
    
    # Relatórios de Pessoas
    path('relatorios/pessoas/', views.relatorios_pessoas, name='relatorios_pessoas'),
    path('relatorios/pessoas/exportar-excel/', views.exportar_pessoas_excel, name='exportar_pessoas_excel'),
    path('relatorios/pessoas/exportar-pdf/', views.exportar_pessoas_pdf, name='exportar_pessoas_pdf'),

    
]

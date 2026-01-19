import logging

logger = logging.getLogger('acessos')

class LogAcessoMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        usuario = request.user.username if request.user.is_authenticated else 'Anônimo'
        ip = request.META.get('REMOTE_ADDR', 'Desconhecido')
        metodo = request.method
        caminho = request.path

        logger.info(f"Usuário={usuario} | IP={ip} | Método={metodo} | Caminho={caminho}")

        return self.get_response(request)

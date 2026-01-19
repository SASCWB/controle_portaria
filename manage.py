#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys, socket


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portaria_project.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    # Se não passar argumentos, define o runserver com o IP local
    if len(sys.argv) == 1:
        local_ip = socket.gethostbyname(socket.gethostname())
        sys.argv += ["runserver", f"{local_ip}:8000"]
    main()

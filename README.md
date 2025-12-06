Proyecto Django - Libros Francine Rivers (ES)
--------------------------------------------
Instrucciones rápidas:
1. Crear y activar entorno virtual
   python -m venv venv
   venv\Scripts\activate   (Windows)  or  source venv/bin/activate (mac/linux)
2. Instalar Django:
   pip install django
3. Migrar:
   python manage.py migrate
4. Cargar fixtures (opcional):
   python manage.py loaddata libros/fixtures/libros_initial.json
5. Crear superuser:
   python manage.py createsuperuser
6. Ejecutar servidor:
   python manage.py runserver 127.0.0.1:8000
Accede a:
  - Inicio: http://127.0.0.1:8000/
  - Login: http://127.0.0.1:8000/accounts/login/
  - Libros: http://127.0.0.1:8000/libros/
  - Admin: http://127.0.0.1:8000/admin/
Nota: ALLOWED_HOSTS no contiene 'localhost' per requirement.

# TuPrimeraPaginaGriffone

Proyecto realizado para el curso de Python.
Se trata de una web simple tipo blog desarrollada con Django utilizando el patrón MVT.

## Funcionalidades
- Crear autores
- Crear categorías
- Crear posts
- Buscar posts por título

## Modelos
- Autor
- Categoria
- Post

## Cómo ejecutar el proyecto

1. Crear y activar entorno virtual:
   python -m venv venv  
   venv\Scripts\activate  

2. Instalar Django:
   pip install django  

3. Aplicar migraciones:
   python manage.py makemigrations  
   python manage.py migrate  

4. Ejecutar el servidor:
   python manage.py runserver  

5. Abrir en el navegador:
   http://127.0.0.1:8000/

## Orden sugerido para probar
1. Crear uno o más autores
2. Crear categorías
3. Crear posts
4. Buscar posts por título

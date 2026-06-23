from app import app
from flask import render_template, abort
from app.models.course_model import get_courses, get_course_by_id

@app.route('/')
def index():
    lista_de_cursos = get_courses()
    return render_template('index.html', courses=lista_de_cursos)

@app.route('/curso/<int:course_id>')
def curso_detalhes(course_id):
    # Busca o curso específico pelo ID enviado na URL
    curso = get_course_by_id(course_id)
    
    # Se o curso não existir (ex: /curso/99), joga um erro 404 de página não encontrada
    if curso is None:
        abort(404)
        
    return render_template('curso.html', course=curso)
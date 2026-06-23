from flask import Flask

# Configuramos as pastas de templates e arquivos estáticos dentro da estrutura MVC
app = Flask(__name__, 
            template_folder='views/templates', 
            static_folder='views/static')

# Importamos o controller para registrar as rotas
from app.controllers import course_controller
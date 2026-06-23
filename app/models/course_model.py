def get_courses():
    return [
        {"id": 1, "title": "Curso de Python Pro", "category": "Backend", "description": "Aprenda Python do zero ao avançado com projetos reais.", "duration": "40h"},
        {"id": 2, "title": "Desenvolvimento Web com Angular", "category": "Frontend", "description": "Domine o framework para SPAs robustas.", "duration": "35h"},
        {"id": 3, "title": "APIs escaláveis com NestJS", "category": "Backend", "description": "Construa backends eficientes com TypeScript.", "duration": "30h"},
        {"id": 4, "title": "Fundamentos de Linux & Bash", "category": "Infraestrutura", "description": "Domine o terminal e automação de scripts.", "duration": "20h"},
        {"id": 5, "title": "Bancos de Dados com PostgreSQL", "category": "Dados", "description": "Modelagem, queries complexas e performance.", "duration": "25h"},
        {"id": 6, "title": "Aplicações com Next.js", "category": "Fullstack", "description": "Aprenda Server-Side Rendering e otimização web.", "duration": "45h"}
    ]

def get_course_by_id(course_id):
    courses = get_courses()
    # Busca o curso correspondente ao ID ou retorna None se não achar
    return next((course for course in courses if course["id"] == course_id), None)
import email

from flask import Flask, render_template, request, redirect
import aluno_service
import curso_service
import disciplina_service
import professor_service
app = Flask(__name__)

@app.route("/") 
def index():
    return render_template("index.html", titulo="Minha primeira aplicação Flask")

#SOBRE
@app.route("/sobre")
def sobre():
    return render_template("sobre.html")

#OLA/NOME
@app.route("/ola/<nome>")
def ola(nome):
    return render_template("ola.html", nome=nome)

#IDADE
@app.route("/idade/<int:idade>")
def idade(idade):
    return render_template("idade.html", idade=idade)

#DISCIPLINAS
@app.route("/disciplinas")
def disciplinas():
    lista = ["Programação Web", "Banco de Dados",
             "Redes", "Inglês Técnico"]
    return render_template("disciplinas.html",
                           disciplinas=lista)

#TABUADA
@app.route("/tabuada/<int:n>")
def tabuada(n):
    return render_template("tabuada.html", n=n)

@app.route("/tabuadas")
def tabuadas():
    return render_template("tabuadas.html")

#ALUNO
@app.route("/aluno/")
def listar_alunos():
    alunos = aluno_service.listar()
    return render_template("aluno/listar.html", alunos=alunos)

@app.route("/aluno/<int:id_aluno>/editar")
def editar_aluno(id_aluno):
    aluno = aluno_service.buscar(id_aluno)
    if aluno is None:
        return redirect("/aluno/")
    return render_template("aluno/form.html", aluno=aluno)

@app.route("/aluno/relatorio")
def relatorio_aluno():
    alunos = aluno_service.listar()
    return render_template("aluno/relatorio.html", alunos=alunos)

@app.route("/aluno/novo")
def novo_aluno():
    return render_template("aluno/form.html", aluno=None)

@app.route("/aluno/salvar", methods=["POST"])
def salvar_aluno():
    id_aluno = request.form["id"]
    nome = request.form["nome"]
    telefone = request.form["telefone"]
    cidade = request.form["cidade"]
    if id_aluno == "":
        aluno_service.cadastrar(nome, telefone, cidade)
    else:
        aluno_service.editar(int(id_aluno), nome, telefone, cidade)
    return redirect("/aluno/")

@app.route("/aluno/<int:id_aluno>/remover", methods=["POST"])
def remover_aluno(id_aluno):
    aluno_service.remover(id_aluno)
    return redirect("/aluno/")     

#CURSO
@app.route("/curso/")
def listar_cursos():
    cursos = curso_service.listar()
    return render_template("curso/listar.html", cursos=cursos)

@app.route("/curso/relatorio")
def relatorio_curso():
    cursos = curso_service.listar()
    return render_template("curso/relatorio.html", cursos=cursos)

@app.route("/curso/novo")
def novo_curso():
    return render_template("curso/form.html",curso=None)

@app.route("/curso/<int:id_curso>/editar")
def editar_curso(id_curso):
    curso = curso_service.buscar(id_curso)
    if curso is None:
        return redirect("/curso/")
    return render_template("curso/form.html", curso=curso)

@app.route("/curso/salvar", methods=["POST"])
def salvar_curso():
    id_curso = request.form["id"]
    nome = request.form["nome"]
    area = request.form["area"]
    if id_curso == "":
       curso_service.cadastrar(nome, area)
    else:
        curso_service.editar(int(id_curso), nome, area)
    return redirect("/curso/")

@app.route("/curso/<int:id_curso>/remover", methods=["POST"])
def remover_curso(id_curso):
    curso_service.remover(id_curso)
    return redirect("/curso/")

#DISCIPLINA
@app.route("/disciplina/")
def listar_disciplina():
    disciplinas = disciplina_service.listar()
    return render_template("disciplina/listar.html", disciplinas=disciplinas)

@app.route("/disciplina/relatorio")
def relatorio_disciplina():
    disciplinas = disciplina_service.listar()
    return render_template("disciplina/relatorio.html", disciplinas=disciplinas)

@app.route("/disciplina/novo")
def novo_disciplina():
    return render_template("disciplina/form.html",disciplina=None)

@app.route("/disciplina/<int:id_disciplina>/editar")
def editar_disciplina(id_disciplina):
    disciplina = disciplina_service.buscar(id_disciplina)
    if disciplina is None:
        return redirect("/disciplina/")
    return render_template("disciplina/form.html", disciplina=disciplina)

@app.route("/disciplina/salvar", methods=["POST"])
def salvar_disciplina():
    id_disciplina = request.form["id"]
    nome = request.form["nome"]
    carga = request.form["carga"]
    semestre = request.form["semestre"]
    if id_disciplina == "":
       disciplina_service.cadastrar(nome, carga, semestre)
    else:
        disciplina_service.editar(int(id_disciplina), nome, carga, semestre)
    return redirect("/disciplina/")

@app.route("/disciplina/<int:id_disciplina>/remover", methods=["POST"])
def remover_disciplina(id_disciplina):
    disciplina_service.remover(id_disciplina)
    return redirect("/disciplina/")




#PROFESSOR
@app.route("/professor/")
def listar_professor():
    professores = professor_service.listar()
    return render_template("professor/listar.html", professores=professores)

@app.route("/professor/relatorio")
def relatorio_professor():
    professores = professor_service.listar()
    return render_template("professor/relatorio.html", professores=professores)

@app.route("/professor/novo")
def novo_professor():
    return render_template("professor/form.html",professor=None)

@app.route("/professor/<int:id_professor>/editar")
def editar_professor(id_professor):
    professor = professor_service.buscar(id_professor)
    if professor is None:
        return redirect("/professor/")
    return render_template("professor/form.html", professor=professor)

@app.route("/professor/salvar", methods=["POST"])
def salvar_professor():
    id_professor = request.form["id"]
    nome = request.form["nome"]
    email = request.form["email"]
    titulação = request.form["titulação"]
    if id_professor == "":
      professor_service.cadastrar(nome, email, titulação)
    else:
        professor_service.editar(int(id_professor), nome, email, titulação)
    return redirect("/professor/")

@app.route("/professor/<int:id_professor>/remover", methods=["POST"])
def remover_professor(id_professor):
    professor_service.remover(id_professor)
    return redirect("/professor/")










#Sempre no final do arquivo.
if __name__ == "__main__":
    # host=0.0.0.0 permite o encaminhamento da porta no Codespaces.
    app.run(host="0.0.0.0", port=5000, debug=True)

from flask import Flask, request, jsonify

from models.Usuario import Usuario
from models.InstituicaoEnsino import InstituicaoEnsino
from helpers.data import getInstituicoesEnsino

app = Flask(__name__)

usuario = Usuario(1, "João", "00011122233", "2025-10-09")
usuarios = [usuario]

# Instituições de Ensino.
instituicoesEnsino = getInstituicoesEnsino()


@app.get("/")
def index():
    return '{"versao":"2.0.0"}', 200


@app.get("/usuarios")
def getUsuarios():
    return jsonify([usuario.to_json() for usuario in usuarios]), 200


@app.get("/usuarios/<int:id>")
def getUsuariosById(id: int):
    if id >= len(usuarios):
        return {"message": "Usuario não encontrado"}, 404
    return jsonify(usuarios[id].to_json()), 200


@app.post("/usuarios")
def setUsuarios():
    data = request.get_json()
    
    if not data or 'nome' not in data:
        return jsonify({
            "error": "Missing required field: nome"
        }), 400
    
    novo_usuario = Usuario(
        id=len(usuarios),
        nome=data['nome'],
        cpf=data.get('cpf', ''),
        data_nascimento=data.get('data_nascimento', '')
    )
    
    usuarios.append(novo_usuario)
    return jsonify(novo_usuario.to_json()), 201


@app.get("/instituicoesensino")
def getInstituicoesEnsino():
    instituicoesEnsinoJson = [instituicao.to_json() for instituicao in instituicoesEnsino]
    return jsonify(instituicoesEnsinoJson), 200


@app.get("/instituicoesensino/<int:id>")
def getInstituicoesEnsinoById(id: int):
    ieDict = instituicoesEnsino[id].to_json()
    return jsonify(ieDict), 200

@app.put("/usuarios/<int:id>")
def updateUsuario(id: int):
    try:
        if id >= len(usuarios):
            return {"message": "Usuario não encontrado"}, 404
        
        data = request.get_json()
        if not data or 'nome' not in data:
            return {"error": "Missing required field: nome"}, 400
            
        usuarios[id] = Usuario(
            id=id,
            nome=data['nome'],
            cpf=data.get('cpf', usuarios[id].cpf),
            data_nascimento=data.get('data_nascimento', usuarios[id].data_nascimento)
        )
        
        return jsonify(usuarios[id].to_json()), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.patch("/usuarios/<int:id>")
def patchUsuario(id: int):
    if id >= len(usuarios):
        return {"message": "Usuario não encontrado"}, 404
    
    data = request.get_json()
    usuario = usuarios[id]
    
    if 'nome' in data:
        usuario.nome = data['nome']
    if 'cpf' in data:
        usuario.cpf = data['cpf']
    if 'data_nascimento' in data:
        usuario.data_nascimento = data['data_nascimento']
    
    return jsonify(usuario), 200

@app.delete("/usuarios/<int:id>")
def deleteUsuario(id: int):
    try:
        if id >= len(usuarios):
            return {"message": "Usuario não encontrado"}, 404
        
        deleted_usuario = usuarios.pop(id)
        return jsonify(deleted_usuario.to_json()), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.put("/instituicoesensino/<int:id>")
def updateInstituicaoEnsino(id: int):
    try:
        if id >= len(instituicoesEnsino):
            return {"message": "Instituição de ensino não encontrada"}, 404
        
        data = request.get_json()
        
   
        if not data or 'nome' not in data:
            return jsonify({
                "error": "Missing required field: nome"
            }), 400
            
   
        instituicao = instituicoesEnsino[id]
        instituicao.nome = data['nome']
        instituicao.co_uf = data.get('co_uf', instituicao.co_uf)
        instituicao.co_municipio = data.get('co_municipio', instituicao.co_municipio)
        instituicao.qt_mat_bas = data.get('qt_mat_bas', instituicao.qt_mat_bas)
        instituicao.qt_mat_prof = data.get('qt_mat_prof', instituicao.qt_mat_prof)
        instituicao.qt_mat_eja = data.get('qt_mat_eja', instituicao.qt_mat_eja)
        instituicao.qt_mat_esp = data.get('qt_mat_esp', instituicao.qt_mat_esp)
        
        return jsonify(instituicao.to_json()), 200
        
    except Exception as e:
        return jsonify({
            "error": "Invalid request data",
            "message": str(e)
        }), 400

@app.patch("/instituicoesensino/<int:id>")
def patchInstituicaoEnsino(id: int):
    if id >= len(instituicoesEnsino):
        return {"message": "Instituição de ensino não encontrada"}, 404
    
    data = request.get_json()
    ie = instituicoesEnsino[id]
    
    if 'nome' in data:
        ie.nome = data['nome']
    if 'endereco' in data:
        ie.endereco = data['endereco']
    
    return jsonify(ie.to_json()), 200

@app.delete("/instituicoesensino/<int:id>")
def deleteInstituicaoEnsino(id: int):
    if id >= len(instituicoesEnsino):
        return {"message": "Instituição de ensino não encontrada"}, 404
    
    deleted_ie = instituicoesEnsino.pop(id)
    return jsonify(deleted_ie.to_json()), 200

@app.post("/instituicoesensino")
def createInstituicaoEnsino():
    try:
        data = request.get_json()
        

        if not data or 'nome' not in data:
            return jsonify({
                "error": "Missing required field: nome"
            }), 400
        
        nova_instituicao = InstituicaoEnsino(
            codigo=len(instituicoesEnsino),
            nome=data['nome'],
            co_uf=data.get('co_uf', ''),
            co_municipio=data.get('co_municipio', ''),
            qt_mat_bas=data.get('qt_mat_bas', 0),
            qt_mat_prof=data.get('qt_mat_prof', 0),
            qt_mat_eja=data.get('qt_mat_eja', 0),
            qt_mat_esp=data.get('qt_mat_esp', 0)
        )
        
        instituicoesEnsino.append(nova_instituicao)
        return jsonify(nova_instituicao.to_json()), 201
        
    except Exception as e:
        return jsonify({
            "error": "Invalid request data",
            "message": str(e)
        }), 400

#!/bin/sh

set -eu

# Listar alunos
http -a "$ADMIN_USER:$ADMIN_PASSWORD" GET "$API_URL/alunos" X-API-Key:"$API_KEY"

# Consultar aluno
http -a "$ADMIN_USER:$ADMIN_PASSWORD" GET "$API_URL/alunos/95633" X-API-Key:"$API_KEY"

# Filtrar alunos por curso
http -a "$ADMIN_USER:$ADMIN_PASSWORD" GET "$API_URL/alunos" curso=="Engenharia de Computação" X-API-Key:"$API_KEY"

# Cadastrar aluno
http -a "$ADMIN_USER:$ADMIN_PASSWORD" POST "$API_URL/alunos" nusp:=88888888 nome=Bruno email=bruno@usp.br curso=Computacao ano_ingresso:=2026 X-API-Key:"$API_KEY"

# Atualizar aluno
http -a "$ADMIN_USER:$ADMIN_PASSWORD" PUT "$API_URL/alunos/88888888" nome="Bruno Silva" email=bruno@usp.br curso=Computacao ano_ingresso:=2026 X-API-Key:"$API_KEY"

# Remover aluno
http -a "$ADMIN_USER:$ADMIN_PASSWORD" DELETE "$API_URL/alunos/88888888" X-API-Key:"$API_KEY"

# Listar disciplinas
http -a "$ADMIN_USER:$ADMIN_PASSWORD" GET "$API_URL/disciplinas" X-API-Key:"$API_KEY"

# Listar matrículas
http -a "$ADMIN_USER:$ADMIN_PASSWORD" GET "$API_URL/matriculas" X-API-Key:"$API_KEY"
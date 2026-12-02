CREATE TABLE IF NOT EXISTS alunos (
    nusp INTEGER PRIMARY KEY,
    nome TEXT NOT NULL,
    email TEXT NOT NULL,
    curso TEXT NOT NULL,
    ano_ingresso INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS disciplinas (
    codigo_disciplina TEXT PRIMARY KEY,
    nome_disciplina TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS matriculas (
    id_matricula INTEGER PRIMARY KEY,
    nusp INTEGER NOT NULL,
    codigo_disciplina TEXT NOT NULL,
    periodo TEXT NOT NULL,
    nota REAL NOT NULL,
    frequencia REAL NOT NULL,

    FOREIGN KEY (nusp)
        REFERENCES alunos(nusp),

    FOREIGN KEY (codigo_disciplina)
        REFERENCES disciplinas(codigo_disciplina)
);

CREATE TABLE IF NOT EXISTS usuarios (
    login TEXT PRIMARY KEY,
    senha_hash TEXT NOT NULL,
    perfil TEXT NOT NULL DEFAULT 'aluno',
    nusp INTEGER UNIQUE,

    FOREIGN KEY (nusp)
        REFERENCES alunos(nusp)
        ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS matriculas_nusp
    ON matriculas(nusp);

CREATE INDEX IF NOT EXISTS matriculas_codigo_disciplina
    ON matriculas(codigo_disciplina);
from peewee import FloatField, ForeignKeyField, IntegerField, Model, TextField

from core.banco import banco_peewee


class ModeloBase(Model):
    class Meta:
        database = banco_peewee


class AlunoORM(ModeloBase):
    nusp = IntegerField(primary_key=True)
    nome = TextField()
    email = TextField()
    curso = TextField()
    ano_ingresso = IntegerField()

    def to_dict(self):
        return {
            "nusp": self.nusp,
            "nome": self.nome,
            "email": self.email,
            "curso": self.curso,
            "ano_ingresso": self.ano_ingresso,
        }

    class Meta:
        table_name = "alunos"


class DisciplinaORM(ModeloBase):
    codigo = TextField(primary_key=True, column_name="codigo_disciplina")
    nome = TextField(column_name="nome_disciplina")

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "nome": self.nome,
        }

    class Meta:
        table_name = "disciplinas"


class MatriculaORM(ModeloBase):
    id_matricula = IntegerField(primary_key=True)

    aluno = ForeignKeyField(
        AlunoORM, field=AlunoORM.nusp, column_name="nusp", object_id_name="aluno_id"
    )

    disciplina = ForeignKeyField(
        DisciplinaORM,
        field=DisciplinaORM.codigo,
        column_name="codigo_disciplina",
        object_id_name="disciplina_id",
    )

    periodo = TextField()
    nota = FloatField()
    frequencia = FloatField()

    def to_dict(self):
        return {
            "id_matricula": self.id_matricula,
            "aluno": self.aluno.to_dict(),
            "disciplina": self.disciplina.to_dict(),
            "periodo": self.periodo,
            "nota": self.nota,
            "frequencia": self.frequencia,
        }

    class Meta:
        table_name = "matriculas"


class UsuarioORM(ModeloBase):
    login = TextField(primary_key=True)
    senha_hash = TextField()
    perfil = TextField(default="aluno")

    aluno = ForeignKeyField(
        AlunoORM,
        null=True,
        unique=True,
        column_name="nusp",
        object_id_name="aluno_id",
        on_delete="CASCADE",
    )

    class Meta:
        table_name = "usuarios"

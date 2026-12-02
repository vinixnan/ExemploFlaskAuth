import os
from secrets import compare_digest

from flask import Flask, request

from core.banco import banco_peewee
from core.definitions import DEBUG
from rotas import api


def criar_app():
    app = Flask(__name__)

    api_key = os.environ.get("API_KEY")

    if not api_key:
        raise RuntimeError("Defina API_KEY no arquivo .env.")

    @app.get("/health")
    def health():
        return {"status": "ok"}, 200

    @app.before_request
    def verificar_api_key():
        # Healthcheck não exige autenticação
        if request.endpoint == "health":
            return None

        chave = request.headers.get("X-API-Key", "")

        if not compare_digest(chave.encode("utf-8"), api_key.encode("utf-8")):
            return (
                {"erro": "API Key ausente ou inválida"},
                401,
                {"WWW-Authenticate": 'ApiKey realm="universidade"'},
            )

    app.register_blueprint(api)

    @app.teardown_appcontext
    def fechar_banco(erro=None):
        if not banco_peewee.is_closed():
            banco_peewee.close()

    return app


app = criar_app()

if __name__ == "__main__":
    app.run(
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "5000")),
        debug=DEBUG,
        threaded=True,
        use_reloader=False,
    )

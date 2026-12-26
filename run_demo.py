import argparse
import os
import secrets

import uvicorn


def main():
    parser = argparse.ArgumentParser(description="Inicia o Task Manager para testes locais.")
    parser.add_argument("--port", type=int, default=8000, help="Porta HTTP (padrão: 8000)")
    args = parser.parse_args()

    token = secrets.token_urlsafe(32)
    os.environ["TASK_API_TOKEN"] = token

    print(f"Token temporário para a interface: {token}", flush=True)
    print(f"Abrindo Task Manager em http://127.0.0.1:{args.port}/", flush=True)
    print("Pressione Ctrl+C para encerrar o servidor.", flush=True)

    uvicorn.run("app.main:app", host="127.0.0.1", port=args.port)


if __name__ == "__main__":
    main()

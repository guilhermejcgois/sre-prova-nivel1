# Guia de Deploy e Rollback

## Como fazer deploy

1. Construa e teste localmente:

```sh
docker build -t sre-app:1.0.1 app/
docker run -p 8080:8080 sre-app:1.0.1
```

2. Instale as dependÊncias e execute os testes

```sh
uv sync --frozen --group dev
uv run pytest
```

3. Execute o deploy:

```sh
./deploy.sh 1.0.1
```

4. Monitore a aplicação

```sh
./monitor.sh
```

## Como fazer rollback

Se algo der errado após o deploy:

1. EXecute o rollback

```sh
./rollback.sh
```

2. Verifique se a versão anterior voltou:

```sh
curl http://localhost:8080/health
```

3. Investigue o problema antes de tentar novo deploy

## Checklist de Deploy

- Testes passando localmente
- Pipeline do Github passou
- Versão anterior está taggeada
- Notificou a equipe
- Monitore por 15 minutos após deploy

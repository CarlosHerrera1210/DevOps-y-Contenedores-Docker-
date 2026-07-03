# MEVIPLAST - Sistema web interno

Proyecto integrador para sustentar una aplicacion web interna de MEVIPLAST con frontend empresarial, backend Flask, base de datos MySQL, Dockerfiles, Docker Compose, red, volumen persistente, GitHub y GitHub Actions.

La interfaz visible corresponde a la landing empresarial trabajada en ingenieria de software. La capa tecnica de contenedores y automatizacion queda implementada en el repositorio, sin mostrar textos tecnicos dentro de la landing principal.

## Servicios

- `frontend`: landing MEVIPLAST servida por Nginx en `http://localhost:8080`.
- `backend`: API Flask en `http://localhost:5000`.
- `db`: MySQL 8 con volumen persistente.
- Red Docker: `meviplast_network`.
- Volumen: `meviplast_mysql_data`.

## Ejecutar

```bash
docker compose up -d --build
```

## Verificar

```bash
docker compose ps
docker images
docker network ls
docker volume ls
curl http://localhost:5000/api/health
curl http://localhost:5000/api/productos
```

## Detener

```bash
docker compose down
```

## Repositorio

```bash
git remote add origin https://github.com/CarlosHerrera1210/DevOps-y-Contenedores-Docker-.git
git branch -M main
git push -u origin main
```

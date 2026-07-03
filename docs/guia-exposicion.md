# Guia de exposicion - 30 minutos

## Introduccion - 5 minutos

- Nombre: Sistema web interno para MEVIPLAST.
- Problema: organizar y presentar la operacion empresarial en una plataforma web.
- Objetivo: integrar interfaz, backend, datos y despliegue reproducible.
- Usuarios: administracion, supervisores, operarios y clientes.

## Arquitectura - 10 minutos

Explicar:

- Frontend HTML/CSS/JS.
- Backend Flask.
- Base de datos MySQL.
- Dockerfiles.
- Docker Compose.
- Red y volumen.
- GitHub y GitHub Actions.

## Demostracion en vivo - 10 minutos

Comandos:

```bash
docker compose up -d --build
docker compose ps
docker images
docker network ls
docker volume ls
curl http://localhost:5000/api/health
git log --oneline --graph --all
git branch
```

Mostrar:

- Aplicacion funcionando en `http://localhost:8080`.
- Contenedores activos.
- Imagenes Docker.
- Red y volumen.
- Repositorio GitHub.
- Pipeline GitHub Actions.

## Conclusiones - 5 minutos

- Se integro el frontend empresarial con infraestructura de contenedores.
- Se implemento persistencia con MySQL.
- Se automatizo validacion con GitHub Actions.
- Se fortalecio el manejo de Git, GitHub y Docker Compose.

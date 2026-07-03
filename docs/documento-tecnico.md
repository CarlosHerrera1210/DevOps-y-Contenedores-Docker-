# Documento tecnico - MEVIPLAST

## Nombre del proyecto

Sistema web interno para MEVIPLAST.

## Problema que resuelve

MEVIPLAST necesita una plataforma que presente su operacion, productos, proceso comercial y acceso al sistema interno de forma organizada, con una base tecnica reproducible para despliegue y sustentacion.

## Objetivo general

Implementar un sistema web interno con frontend empresarial, backend Flask, base de datos MySQL y entorno multi-contenedor administrado con Docker Compose.

## Usuarios beneficiados

- Administracion.
- Supervisores.
- Operarios.
- Area comercial.
- Clientes interesados en productos de empaque.

## Tecnologias utilizadas

- HTML, CSS y JavaScript.
- Python Flask.
- MySQL.
- Docker.
- Docker Compose.
- Git y GitHub.
- GitHub Actions.

## Arquitectura

Usuario -> Frontend HTML/CSS/JS -> Backend Python Flask -> MySQL.

El frontend se sirve mediante Nginx. El backend expone una API REST. MySQL conserva la informacion mediante un volumen Docker. Docker Compose levanta todos los servicios y los conecta mediante una red bridge dedicada.

## Decisiones tecnicas

- Separar frontend, backend y base de datos para mejorar mantenibilidad.
- Usar MySQL con volumen persistente para conservar datos.
- Usar Docker Compose para reproducir el entorno completo.
- Usar GitHub Actions para validar el proyecto en cada push.

## Demostracion

Comandos principales:

```bash
docker compose up -d --build
docker compose ps
docker images
docker network ls
docker volume ls
curl http://localhost:5000/api/health
```

## Mejoras futuras

- Autenticacion conectada al backend.
- Panel administrativo con datos reales.
- Pruebas automatizadas.
- Despliegue en nube.
- Monitoreo y logs centralizados.

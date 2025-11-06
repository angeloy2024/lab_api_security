🧩 API Security Lab – Flask + PostgreSQL + Docker
📘 Descripción general

Este laboratorio tiene como propósito enseñar los fundamentos de seguridad en APIs RESTful, mediante la creación de una API en Flask que utiliza autenticación JWT, encriptación con bcrypt, y una base de datos PostgreSQL dentro de un entorno Dockerizado.

El laboratorio también permite realizar pruebas controladas de ataques comunes, como fuerza bruta, inyección SQL y manipulación de tokens JWT, en un entorno seguro.

🧠 Objetivos del laboratorio

Comprender las vulnerabilidades más comunes en APIs REST.

Implementar autenticación segura con JWT.

Aplicar Rate Limiting y validaciones de entrada.

Realizar ataques éticos controlados para analizar comportamientos.

Aprender a desplegar una API segura usando Docker y PostgreSQL.

⚙️ Requisitos previos

Antes de ejecutar el laboratorio, asegúrate de tener instalado:

sudo apt update && sudo apt upgrade -y
sudo apt install -y docker.io docker-compose python3 git curl jq
sudo systemctl enable --now docker

🧰 Ejecución

🐳 Con Docker (modo recomendado)
cd lab_api_security
docker compose up --build -d


Para verificar logs:

docker compose logs -f


La API quedará disponible en:
👉 http://localhost:5000


🔑 Ejemplos de uso
1️⃣ Registrar usuario
curl -X POST http://localhost:5000/auth/register \
-H "Content-Type: application/json" \
-d '{"username":"alice","password":"Pass1234!"}'

2️⃣ Iniciar sesión (obtener token)
curl -X POST http://localhost:5000/auth/login \
-H "Content-Type: application/json" \
-d '{"username":"alice","password":"Pass1234!"}' | jq

3️⃣ Acceder a endpoint protegido
TOKEN=<el_token_que_recibiste>
curl -H "Authorization: Bearer $TOKEN" http://localhost:5000/api/users

4️⃣ Consultar endpoint público
curl http://localhost:5000/api/public

⚔️ Escenarios de ataque

🧨 1. Fuerza bruta en /auth/login

Usa Postman Runner o scripts de bash/python para probar múltiples combinaciones.
La API tiene rate limiting (10/min), observa cómo responde con código 429 Too Many Requests.

for i in {1..15}; do
  curl -X POST http://localhost:5000/auth/login \
    -H "Content-Type: application/json" \
    -d '{"username": "alice", "password": "Pass123'$i'!"}'
  echo ""
done

🧨 2. Inyección SQL

curl -X POST http://localhost:5000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "'\'' OR '\''1'\''='\''1", "password": "x"}'

🧨 3. Manipulación de JWT

demostrar qué pasa si un atacante modifica un JWT (payload o algoritmo) sin conocer la SECRET_KEY, y contrastar con el caso en que sí conoce la clave.

=== JWT DEMO (laboratorio) ===

Token original:
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJhbGljZSIsImV4cCI6MTc2MjM5MzgxNX0.Wg2x3d1XV7PCWUyEiaz6FmVkqOPUSuUQPar1W9u7ABM 

1) Decodificación (sin verificar firma):
Header: {
  "alg": "HS256",
  "typ": "JWT"
}
Payload: {
  "sub": "1",
  "username": "alice",
  "exp": 1762393815
}
Signature (base64url): Wg2x3d1XV7PCWUyEiaz6FmVkqOPUSuUQPar1W9u7ABM
exp (epoch): 1762393815
exp (UTC): 2025-11-06 01:50:15 UTC

---

2) Token manipulado (De alice a admin en "username"):
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJhZG1pbiIsImV4cCI6MTc2MjM5MzgxNX0.Wg2x3d1XV7PCWUyEiaz6FmVkqOPUSuUQPar1W9u7ABM

Este token modificado debería devolver 401 o 'Invalid token'.

---

3) Token con alg:none (sin firma):
eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJhbGljZSIsImV4cCI6MTc2MjM5MzgxNX0.

---


INSTRUCCIONES RÁPIDAS (curl):
1) Probar token manipulado (espera 401 si el servidor verifica firma):
   curl -i -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJhZG1pbiIsImV4cCI6MTc2MjM5MzgxNX0.Wg2x3d1XV7PCWUyEiaz6FmVkqOPUSuUQPar1W9u7ABM" http://localhost:5000/api/users

2) Probar token alg:none (espera 401 si el servidor no acepta alg:none):
   curl -i -H "Authorization: Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJhbGljZSIsImV4cCI6MTc2MjM5MzgxNX0." http://localhost:5000/api/users


🛡️ Medidas de defensa implementadas
Mecanismo	            Descripción
JWT Tokens	            Autenticación basada en firmas HS256
bcrypt	Hash            seguro de contraseñas
Rate Limiting	        Control de intentos por IP
Validación de entradas	Rechazo de peticiones malformadas

🧩 Créditos

Autores: Angel Miguel Oyola Hernandez y Juan Carlos Oyola Hernandez

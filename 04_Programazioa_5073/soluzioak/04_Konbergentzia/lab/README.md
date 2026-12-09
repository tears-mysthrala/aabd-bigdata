# Laboratorio local · Konbergentzia 5073.4

Desde este directorio, usa Python 3.13 con `uv sync --locked`. Para verificar
cache, lectura y escritura, S3 y fallos temporales, ejecuta
`uv run --locked pytest -q`. Estos tests no usan una cuenta AWS.
Para reproducir el latch y el rearme, ejecuta `python edge_latch.py`.

## Docker y PostgreSQL

```sh
docker build --target script -t konbergentzia-script .
docker run --rm --network none konbergentzia-script
export LAB_DB_PASSWORD="$(openssl rand -hex 24)"
docker compose -p konbergentzia-lab up -d --build --wait
address="$(docker compose -p konbergentzia-lab port web 8000)"
curl --fail "http://$address/health"
curl --fail "http://$address/db"
docker compose -p konbergentzia-lab down --volumes
unset LAB_DB_PASSWORD
```

El primer contenedor imprime un mensaje y termina. Editar solo el script en una
copia y reconstruir permite observar la reutilización de la imagen y el
directorio de trabajo. En Compose, la API solo se publica en localhost y el
puerto de PostgreSQL queda en la red interna. La ruta /db confirma SELECT 1.
El último comando retira los contenedores y los volúmenes de ese proyecto.

## MQTT · práctica 4.3

El broker y los clientes se ejecutan dentro del mismo contenedor, que
solo tiene acceso a loopback. La primera publicación espera a que arranque
el broker. Cada suscripción termina tras dos mensajes o un tiempo de espera
de cinco segundos.

```sh
(
  set -eu
  broker=$(docker run --rm -d --network none --entrypoint mosquitto eclipse-mosquitto:2)
  trap 'docker stop "$broker" >/dev/null' EXIT

  docker exec "$broker" sh -ec '
    for attempt in 1 2 3 4 5; do
      if mosquitto_pub -h 127.0.0.1 -t etxea/sala/argi -m on -r 2>/dev/null; then
        exit 0
      fi
      sleep 1
    done
    echo "Mosquitto no respondió en el tiempo esperado." >&2
    exit 1
  '
  docker exec "$broker" mosquitto_pub -h 127.0.0.1 -t etxea/sala/tenperatura -m 21 -r
  docker exec "$broker" mosquitto_pub -h 127.0.0.1 -t etxea/sukaldea/tenperatura -m 23 -r
  docker exec "$broker" mosquitto_sub -h 127.0.0.1 -t 'etxea/+/tenperatura' -C 2 -W 5 -v
  docker exec "$broker" mosquitto_sub -h 127.0.0.1 -t 'etxea/sala/#' -C 2 -W 5 -v
)
```

La primera suscripción recibe las dos temperaturas. La segunda recibe el
estado de la luz y la temperatura de la sala. El contenedor se retira al
salir del bloque.

## AWS Academy · prácticas 2.3, 2.5, 2.6, 3.3, 3.5 y 7.1

Usa credenciales de sesión del Learner Lab y una región habilitada por el curso.
Verifica primero con `aws sts get-caller-identity`. Para el inventario del 2.6,
usa `aws ec2 describe-instances`, `aws s3 ls` y `aws rds describe-db-instances`.
Registra solo los recursos de la práctica.

- **2.3.** Ejecuta el Flask de los apuntes, prepara una aplicación web del lab
  y conserva el HTTP 200 de /health. En el bucket privado de la práctica, usa
  `aws s3 cp` para subir y recuperar un archivo pequeño y compara sus hashes.
  [Credenciales Boto3](https://docs.aws.amazon.com/boto3/latest/guide/credentials.html).
- **2.5.** Ejecuta `uv run --locked python compare_models.py MODELO_RAPIDO MODELO_COMPARACION`.
  Usa identificadores habilitados para Converse. Las dos últimas consultas
  usan el mismo enunciado. Analiza exactitud y completitud por separado de
  los tiempos observados. [Ejemplos AWS Bedrock](https://docs.aws.amazon.com/code-library/latest/ug/python_3_bedrock-runtime_code_examples.html).
- **3.3 y 3.5.** El target web crea la imagen de la API. La
  [plantilla manual](ci-deploy.example.yml) ejecuta tests, publica en el
  repositorio ECR de la práctica y despliega por digest en un servicio ECS
  existente. Configura el entorno GitHub `aws-academy`, sus Secrets temporales
  y las variables indicadas. El servicio requiere un endpoint HTTPS, una
  definición de tarea base y permiso para registrar una revisión.
  [Autenticación ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry_auth.html).
- **7.1.** Crea una tabla DynamoDB de práctica con clave de partición `pk`
  y clave de ordenación `sk`, ambas String. Configura `LAB_QUESTIONS_TABLE`,
  `LAB_MODEL_ID` y la clave de aplicación `LAB_API_KEY` como secreto de la
  tarea. Verifica primero /health. Llama a POST /galdera con cabecera
  X-API-Key y cuerpo JSON con el campo question. Repite la pregunta y
  comprueba que la segunda respuesta lleva cached=true. Usa solo entradas
  sintéticas y registra el comportamiento con una credencial caducada en
  un entorno de prueba. Configura `LAB_EXPORT_BUCKET` para el proceso
  de exportación. Ejecuta `uv run --locked python export_day.py AAAA-MM-DD`
  una vez cerrada la fecha UTC y comprueba objeto y número de filas. Repetir
  la exportación actualiza la misma ruta de esa fecha.

```mermaid
flowchart LR
  A[Cliente HTTPS] --> B[FastAPI en ECS]
  B --> C[DynamoDB: cache e historial]
  B --> D[Bedrock Converse]
  C --> E[Exportador diario]
  E --> F[S3 privado]
  B --> G[CloudWatch: latencia y errores]
```

El rol de la API necesita Converse para el modelo elegido y GetItem/PutItem
sobre la tabla. El exportador usa Query y PutObject sobre el prefijo de
destino. Mantén roles diferenciados y S3 con acceso público bloqueado.
Usa una puerta HTTPS con autenticación, un límite de peticiones y métricas
sin preguntas, respuestas ni credenciales. La cabecera de este ejemplo es
compartida y la cache se limita a un grupo de prácticas con datos sintéticos.
Dos peticiones simultáneas pueden invocar Bedrock antes de que se llene la
cache. La escritura condicional conserva el resultado ganador.

Al finalizar en la cuenta de prácticas, comprueba el inventario propio,
detén el servicio del ejercicio y retira sus revisiones e imágenes temporales,
su tabla y su bucket según el protocolo del curso. Registra la comprobación
del endpoint y el cierre de recursos en el acta local del lab.

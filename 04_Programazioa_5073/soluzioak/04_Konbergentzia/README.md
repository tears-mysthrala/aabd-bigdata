# Programación 5073 · Convergencia Tecnológica

Preparación de las 29 prácticas numeradas de la edición sincronizada el 27 de noviembre.
Los diseños son propuestas de trabajo. Las pruebas de AWS, hardware y equipo se completan en el lab.

- [Apuntes 5073.4](https://github.com/tears-mysthrala/aabd-bigdata/blob/ccda93df57d076b81d1a94b38c76242da046091a/materialak/5073_4_Konbergentzia.pdf)
- [Notebook docente con código base](https://github.com/tears-mysthrala/aabd-bigdata/blob/ccda93df57d076b81d1a94b38c76242da046091a/materialak/4_Apunteetako_ADIBIDEAK_URLa.ipynb)

## 1 · Convergencia

| Práctica | Propuesta |
| --- | --- |
| 1.1 | Reloj conectado = sensores de movimiento y pulso + Bluetooth + análisis. Navegador del coche = GNSS + red móvil + cálculo de rutas. Altavoz = micrófonos + Wi-Fi + reconocimiento de voz. En 2005 el navegador dedicado ya guiaba con mapas locales, con menos acceso a tráfico en vivo y actualizaciones. |
| 1.2 | Humedad de suelo, temperatura y luz → ESP32 → MQTT → series temporales → panel. El riego funciona localmente con histéresis. La nube agrega históricos para estimar necesidades. Para un operador basta un registro auditable. Un registro distribuido puede servir cuando varios operadores necesitan verificar la misma trazabilidad. |
| 1.3 | En la fábrica conectada, sin sensores se pierde observabilidad, sin red se pierde supervisión central, sin nube se pierde análisis histórico remoto y sin IA siguen los umbrales locales. La sensórica fiable es crítica para esta monitorización. |

## 2 · Cloud y AWS Academy

| Práctica | Propuesta |
| --- | --- |
| 2.1 | Spotify y Gmail son SaaS porque se consume la aplicación. Elastic Beanstalk/Heroku son PaaS porque se despliega una aplicación sobre una plataforma gestionada. EC2 es IaaS porque el usuario administra el sistema y lo que instala. |
| 2.2 | Comercio con S3 → AWS. Banco con Windows Server y Active Directory → Azure por afinidad de identidad y operación. Agencia con BigQuery y Gemini → GCP por cercanía a sus datos y herramientas. |
| 2.3 | Activa Learner Lab, verifica identidad mediante STS, crea un bucket privado y sube un fichero pequeño. Valida Flask localmente y luego en el servicio del lab. Evidencia: hash de la copia descargada, respuesta HTTP externa y confirmación de cierre de los recursos temporales. |
| 2.4 | Fotos y artefactos ML → objetos S3. Pedidos y facturas → RDS con integridad transaccional. Parquet de ventas → S3 y Athena sobre particiones. Carrito → DynamoDB con clave por carrito y validación de latencia. |
| 2.5 | Prepara tres preguntas cortas y una compleja. Registra modelo, entrada, salida y tiempo. Para comparar calidad y latencia, repite la misma pregunta compleja con ambos modelos y separa el arranque en frío. Usa como base el ejemplo Bedrock/Gemini del notebook. |
| 2.6 | (1) Inventaría EC2, S3 y RDS con los comandos del PDF. (2) Etiqueta el responsable. (3) Procesa en la región del bucket y limita descargas. (4) Reserva como ejemplo 50 USD para prácticas, 30 para integración y 20 de margen. (5) Comprueba servicios, volúmenes, objetos y consumo al cierre. |

## 3 · Contenedores y CI

| Práctica | Propuesta |
| --- | --- |
| 3.1 | Fija imagen base y directorio de trabajo. Copia dependencias antes del código. Construye y verifica que el script devuelve el valor esperado. Cambia solo el código y comprueba qué capa vuelve a construirse. |
| 3.2 | Web y PostgreSQL en una red de Compose. Publica la web en localhost, usa el nombre de servicio para conectar a Postgres y lee la contraseña desde su entorno. Añade healthcheck al servicio y comprueba SELECT 1 desde una ruta de la web. Detén el proyecto con compose down. |
| 3.3 | Usa una versión de 3.1 que sirva HTTP. Publica la imagen en ECR y despliega el digest en el lab. Verifica /health por HTTPS. ECR, rol del servicio, configuración de red y TLS se añaden respecto a local. Registra el cierre del servicio y el repositorio de prueba. |
| 3.4 | Blog y API pequeña → contenedores gestionados por menor carga operativa. Más de 50 servicios multi-cloud → Kubernetes si el equipo necesita una API común y tiene capacidad para operar clústeres. |
| 3.5 | Separa tests de PR y despliegue manual dependiente de tests. Si fallan, se omite la publicación. Con permisos, usa identidad federada con rol limitado. Si el lab ofrece credenciales temporales, incluye el token de sesión en Secrets del entorno y comprueba vigencia al ejecutar. |

## 4 · IoT y Edge AI

| Práctica | Propuesta |
| --- | --- |
| 4.1 | Sensor ultrasónico → ESP32 → LoRaWAN a gateway y MQTT a plataforma → histórico de llenado. Valida las lecturas y prioriza contenedores próximos al umbral. |
| 4.2 | El PDF enumera cuatro casos. Riego → ESP32. Prensa → Uno Q para separar lectura determinista y análisis tabular auxiliar. Vídeo OpenCV → Raspberry Pi 5. Dos cámaras, ROS 2, CAN-FD y SLM → Ventuno Q como candidato sujeto a drivers, memoria y pruebas de latencia. |
| 4.3 | Topics etxea/sala/argi, etxea/sala/tenperatura y etxea/sukaldea/tenperatura. Usa etxea/+/tenperatura para temperaturas por habitación y etxea/sala/# para todo el subárbol de la sala. |
| 4.4 | Parada <10 ms → control local determinista con seguridad certificada. Reentrenamiento de 500 máquinas → nube o clúster. Whisper y YOLO sin enlace → Edge con memoria suficiente. LED y Kibana → híbrido con visualización local y exportación asíncrona. |
| 4.5 | Sonda → ESP32/gateway → red MQTT/TLS → IoT Core → Kinesis y Lambda para limpieza → S3 y Athena → QuickSight. Usa el modelo para estimar llenado y un planificador para proponer rutas según capacidad y distancia. |
| 4.6 | Pi: TFLite para reconocer gestos. Mide latencia por fotograma y errores bajo distinta iluminación. Uno Q: 0,78 supera el umbral 0,70 y fija estado 2. El siguiente 0,05 mantiene el estado 2 por latch. Tras revisar la causa, prueba el rearme de mantenimiento desde la WebUI del Lab 2 y confirma la siguiente evaluación en el simulador. |
| 4.7 | Con los supuestos del PDF, 4 MB caben en Uno Q con aviso local. Para YOLO de 50 MB y SLM de 3B a 4 bits, la fórmula da 1,8 GB para el SLM y queda por dimensionar runtime, vídeo y KV cache. Ventuno Q de 16 GB es candidato. 70B a 4 bits da 42 GB antes de embeddings, concurrencia y LoRA. DGX Spark 128 GB es candidato sujeto a una prueba de carga. Con 4.000–4.200 EUR y 850 EUR/mes, amortización bruta 4,7–4,9 meses. Para la neta divide compra entre cuota evitada menos coste operativo. El PDF carece de cuota evitada para los primeros dos casos. |

## 5 · Blockchain

| Práctica | Propuesta |
| --- | --- |
| 5.1 | Ejecuta [notebook SHA-256](sha256_5_1.ipynb) o el [script](sha256_5_1.py). La misma entrada UTF-8 reproduce el resultado, y una modificación cambia numerosos bits. |
| 5.2 | Como ejercicio académico, Bitcoin para transferencia sin banco, Ethereum para subasta pública y Hyperledger Fabric para auditoría entre hospitales identificados. Las historias clínicas permanecen fuera de la cadena con acceso controlado. |
| 5.3 | En crowdfunding se reciben aportaciones hasta una fecha. Al alcanzar el objetivo, se habilita el cobro del promotor. Si no se alcanza, cada aportante puede reclamar lo aportado. El registro permite comprobar qué condición se cumplió. |
| 5.4 | Una cooperativa detecta anomalías de cadena de frío. Los técnicos revisan alarmas y un registro compartido guarda hash y versión de lotes de datos y modelo. Las partes verifican si el contenido recibido coincide con el registrado. |

## 6 · Seguridad

| Práctica | Propuesta |
| --- | --- |
| 6.1 | Suplantación de sensor → certificado individual y ACL de topic. Exposición de S3 → bloqueo público e IAM por prefijo. Lectura web de resultados ajenos → autorización por objeto y registro de accesos. |
| 6.2 | Desarrollador → logs:GetLogEvents sobre streams de desarrollo y lectura de imágenes de desarrollo. API → dynamodb:GetItem y dynamodb:PutItem sobre su tabla. Analista → s3:GetObject en datos y permisos de consulta en un workgroup Athena. La consulta necesita acceso al catálogo y escritura acotada en el prefijo de resultados. Sustituye los recursos por ARN concretos del lab. |
| 6.3 | Checklist: HTTPS, identidad por petición, rol mínimo, actualización con lock, alertas de errores 5xx, responsable de respuesta y revisión de permisos con restauración de muestra. CloudWatch registra tiempos y códigos sin incluir tokens ni cuerpos de peticiones. |

## 7 · Mini-proyecto

**7.1.** Cliente HTTPS → FastAPI en contenedor AWS → DynamoDB (cache/historial)
y Bedrock (generación). Un proceso con permisos propios exporta por fecha a
S3 en JSON o Parquet. CloudWatch recibe estado y latencia. Usa una clave de
cache que incluya prompt, modelo, versión y ámbito de acceso si es privado.
Devuelve 503 claro ante fallos temporales de proveedor y 500 genérico ante
errores internos. Añade el checklist 6.3 al borrador de entrega.

Prepara en el lab una consulta nueva, una consulta repetida servida desde
DynamoDB, un fallo controlado, un objeto exportado y la limpieza final.
El notebook docente aporta el punto de partida de FastAPI. Quedan por
implementar y demostrar las extensiones en el lab.

## Evidencias y código del laboratorio

Las pruebas locales están en [lab](lab/README.md). Incluyen la construcción de
la imagen, la comprobación de PostgreSQL, las suscripciones MQTT y la
simulación del enclavamiento y el rearme sin acceso a GPIO. La API de 7.1 implementa consultas, cache, histórico,
manejo de errores y exportación. Los tests usan Moto para DynamoDB/S3 y un
doble para Bedrock. La plantilla de CI está lista para revisar y activar en
el entorno del curso.

| Prácticas | Evidencia o dependencia |
| --- | --- |
| 1.1–1.3, 2.1–2.2, 2.4, 3.4, 4.1–4.2, 4.4–4.5, 4.7, 5.2–5.4 y 6.1–6.3 | Respuestas de diseño, justificaciones y supuestos en esta guía. |
| 2.3 y 2.6 | Flask se comprueba localmente. STS, inventario, bucket y despliegue requieren Learner Lab. |
| 2.5 | Script de comparación y prueba local de la secuencia de cinco consultas. Calidad y latencia de modelos requieren Bedrock. |
| 3.1 y 3.2 | Docker local. La API se conecta a PostgreSQL en Compose y ejecuta SELECT 1. |
| 3.3 y 3.5 | Imagen web y plantilla manual para ECR/ECS. Publicación, URL HTTPS y retirada de recursos requieren Learner Lab. |
| 4.3 | Mosquitto local. Las dos suscripciones reciben los mensajes esperados. |
| 4.6 | Simulación del enclavamiento y del rearme. La prueba del botón en la WebUI y el LED de la placa requieren el Lab 2. |
| 5.1 | Notebook y script SHA-256 ejecutados. |
| 7.1 | API y exportación implementadas, tests de integración local con dobles. Falta ejecución contra AWS y prueba externa del endpoint. |

Las decisiones del equipo, la operación física y la aceptación de la entrega
se registran cuando ocurran.

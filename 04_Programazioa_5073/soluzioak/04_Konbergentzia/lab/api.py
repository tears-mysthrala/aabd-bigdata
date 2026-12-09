"""FastAPI con Bedrock, cache e historial DynamoDB. Solo datos de práctica."""

import hashlib
import os
from datetime import UTC, datetime
from functools import lru_cache
from hmac import compare_digest
from typing import Annotated
from uuid import uuid4

import boto3
import psycopg
from botocore.exceptions import BotoCoreError, ClientError
from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, StringConstraints

app = FastAPI()


class Question(BaseModel):
    question: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)
    ]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/db")
def database_health():
    dsn = os.environ.get("LAB_POSTGRES_DSN")
    if not dsn:
        raise HTTPException(404, "Comprobación de PostgreSQL desactivada")
    try:
        with psycopg.connect(dsn, connect_timeout=3) as db:
            row = db.execute("SELECT 1").fetchone()
    except psycopg.OperationalError:
        raise HTTPException(503, "PostgreSQL no disponible") from None
    return {"postgres": row == (1,)}


def authorize(x_api_key: Annotated[str | None, Header()] = None):
    configured = os.environ.get("LAB_API_KEY")
    if not configured:
        raise HTTPException(503, "API de preguntas sin configurar")
    if not x_api_key or not compare_digest(x_api_key.encode(), configured.encode()):
        raise HTTPException(401, "Credencial de aplicación inválida")


@lru_cache(maxsize=1)
def bedrock_client():
    return boto3.client("bedrock-runtime")


@lru_cache(maxsize=1)
def question_table():
    return boto3.resource("dynamodb").Table(os.environ["LAB_QUESTIONS_TABLE"])


def ask_model(client, model, question):
    result = client.converse(
        modelId=model,
        messages=[{"role": "user", "content": [{"text": question}]}],
        inferenceConfig={"maxTokens": 400},
    )
    content = result["output"]["message"]["content"]
    answer = "\n".join(block["text"] for block in content if "text" in block).strip()
    if not answer:
        raise ValueError("Bedrock devolvió una respuesta sin texto")
    return answer


@app.post("/galdera", dependencies=[Depends(authorize)])
def ask(payload: Question):
    model = os.environ.get("LAB_MODEL_ID")
    if not model or not os.environ.get("LAB_QUESTIONS_TABLE"):
        raise HTTPException(503, "Modelo o tabla sin configurar")
    now = datetime.now(UTC)
    fingerprint = hashlib.sha256(
        f"v1\0{model}\0{payload.question}".encode()
    ).hexdigest()
    key = {"pk": f"CACHE#{fingerprint}", "sk": "ANSWER"}
    try:
        table = question_table()
        cached = table.get_item(Key=key, ConsistentRead=True).get("Item")
        if cached is None:
            answer = ask_model(bedrock_client(), model, payload.question)
            try:
                table.put_item(
                    Item={**key, "answer": answer},
                    ConditionExpression="attribute_not_exists(pk)",
                )
            except ClientError as error:
                if error.response["Error"]["Code"] != "ConditionalCheckFailedException":
                    raise
                # A concurrent request won the cache write. Use the stored answer.
                answer = table.get_item(Key=key, ConsistentRead=True)["Item"]["answer"]
        else:
            answer = cached["answer"]
        table.put_item(
            Item={
                "pk": f"DAY#{now.date().isoformat()}",
                "sk": f"{now.isoformat()}#{uuid4()}",
                "question": payload.question,
                "answer": answer,
                "model": model,
                "cached": cached is not None,
            }
        )
    except (BotoCoreError, ClientError, ValueError):
        raise HTTPException(
            503, "Servicio de preguntas temporalmente no disponible"
        ) from None
    return {"answer": answer, "cached": cached is not None}

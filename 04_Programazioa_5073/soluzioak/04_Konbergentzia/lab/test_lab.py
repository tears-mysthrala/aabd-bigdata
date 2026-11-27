import json
from datetime import UTC, datetime
from unittest.mock import Mock

import api
import boto3
import pytest
from botocore.exceptions import ClientError, NoCredentialsError
from compare_models import run
from export_day import export
from fastapi.testclient import TestClient
from moto import mock_aws


@pytest.fixture
def aws_fixture(monkeypatch):
    with mock_aws():
        monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")
        monkeypatch.setenv("LAB_API_KEY", "synthetic-test-key")
        monkeypatch.setenv("LAB_MODEL_ID", "synthetic-model")
        monkeypatch.setenv("LAB_QUESTIONS_TABLE", "galderak")
        table = boto3.resource("dynamodb").create_table(
            TableName="galderak",
            KeySchema=[
                {"AttributeName": "pk", "KeyType": "HASH"},
                {"AttributeName": "sk", "KeyType": "RANGE"},
            ],
            AttributeDefinitions=[
                {"AttributeName": "pk", "AttributeType": "S"},
                {"AttributeName": "sk", "AttributeType": "S"},
            ],
            BillingMode="PAY_PER_REQUEST",
        )
        monkeypatch.setattr(api, "question_table", lambda: table)
        s3 = boto3.client("s3")
        s3.create_bucket(Bucket="aabd-test-export")
        yield table, s3


def model_stub():
    return Mock(
        converse=Mock(
            return_value={
                "output": {"message": {"content": [{"text": "Respuesta de prueba"}]}}
            }
        )
    )


def test_cache_and_daily_export(aws_fixture, monkeypatch):
    table, s3 = aws_fixture
    client_double = model_stub()
    monkeypatch.setattr(api, "bedrock_client", lambda: client_double)
    headers = {"X-API-Key": "synthetic-test-key"}
    question = {"question": "¿Qué es MQTT?"}
    with TestClient(api.app) as http:
        assert http.post("/galdera", json=question).status_code == 401
        assert (
            http.post("/galdera", headers=headers, json={"question": " "}).status_code
            == 422
        )
        first = http.post("/galdera", headers=headers, json=question)
        second = http.post(
            "/galdera", headers=headers, json={"question": "  ¿Qué es MQTT? "}
        )
        assert first.json() == {"answer": "Respuesta de prueba", "cached": False}
        assert second.json() == {"answer": "Respuesta de prueba", "cached": True}
    client_double.converse.assert_called_once()
    key, count = export(table, s3, "aabd-test-export", datetime.now(UTC).date())
    result = s3.get_object(Bucket="aabd-test-export", Key=key)
    assert count == 2
    assert result["ServerSideEncryption"] == "AES256"
    records = json.loads(result["Body"].read())
    assert [record["cached"] for record in records] == [False, True]


@pytest.mark.parametrize(
    "failure",
    [
        NoCredentialsError(),
        ClientError(
            {"Error": {"Code": "ExpiredTokenException", "Message": "expired"}},
            "Converse",
        ),
    ],
)
def test_cloud_error(aws_fixture, monkeypatch, failure):
    table, _ = aws_fixture
    provider = Mock(converse=Mock(side_effect=failure))
    monkeypatch.setattr(api, "bedrock_client", lambda: provider)
    with TestClient(api.app) as http:
        response = http.post(
            "/galdera",
            headers={"X-API-Key": "synthetic-test-key"},
            json={"question": "MQTT"},
        )
    assert response.status_code == 503
    assert table.scan()["Count"] == 0


def test_model_comparison(capsys):
    client_double = model_stub()
    run(client_double, "fast-model-fixture", "large-model-fixture")
    assert client_double.converse.call_count == 5
    calls = client_double.converse.call_args_list
    assert [call.kwargs["modelId"] for call in calls] == ["fast-model-fixture"] * 4 + [
        "large-model-fixture"
    ]
    assert calls[-1].kwargs["messages"] == calls[-2].kwargs["messages"]
    assert capsys.readouterr().out.count("Respuesta de prueba") == 5

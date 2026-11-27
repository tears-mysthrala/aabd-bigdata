"""Exporta el historial de una fecha UTC como JSON en un bucket del laboratorio."""

import argparse
import json
import os
from datetime import date

import boto3
from boto3.dynamodb.conditions import Key


def export(table, s3, bucket, day):
    parameters = {
        "KeyConditionExpression": Key("pk").eq(f"DAY#{day.isoformat()}"),
        "ConsistentRead": True,
    }
    entries = []
    while True:
        page = table.query(**parameters)
        entries.extend(page["Items"])
        if "LastEvaluatedKey" not in page:
            break
        parameters["ExclusiveStartKey"] = page["LastEvaluatedKey"]

    destination = f"questions/date={day.isoformat()}/questions.json"
    s3.put_object(
        Bucket=bucket,
        Key=destination,
        Body=json.dumps(entries, ensure_ascii=False).encode(),
        ContentType="application/json",
        ServerSideEncryption="AES256",
    )
    return destination, len(entries)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("day", type=date.fromisoformat)
    arguments = parser.parse_args()
    table = boto3.resource("dynamodb").Table(os.environ["LAB_QUESTIONS_TABLE"])
    key, count = export(
        table, boto3.client("s3"), os.environ["LAB_EXPORT_BUCKET"], arguments.day
    )
    print(f"{key} · {count} registros")

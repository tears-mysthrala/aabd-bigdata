"""Práctica 2.5. Usa dos modelos explícitos del lab y preguntas sin datos privados."""

import argparse
from time import perf_counter

from api import ask_model, bedrock_client

SHORT = ("¿Qué es IaaS?", "¿Qué es MQTT?", "¿Qué almacena Amazon S3?")
COMPLEX = "Diseña una ingestión IoT tolerante a desconexiones y explica cómo comprobar duplicados."


def run(client, fast_model, comparison_model):
    for model, prompts in (
        (fast_model, (*SHORT, COMPLEX)),
        (comparison_model, (COMPLEX,)),
    ):
        for prompt in prompts:
            start = perf_counter()
            answer = ask_model(client, model, prompt)
            print(f"{model} | {perf_counter() - start:.3f} s | {prompt}\n{answer}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("fast_model")
    parser.add_argument("comparison_model")
    args = parser.parse_args()
    run(bedrock_client(), args.fast_model, args.comparison_model)

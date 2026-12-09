# %% [markdown]
# # GenAI · 5.3 Txostenetik JSON zorrotza
#
# Ariketa honetako CNC txostena ikasgelako adibide fikziozkoa da.
# Bi txanden ekoizpena batu eta atzoko bi pieza akastunak baztertu:
# 180 + 70 = 250, 9 + (11 - 2) = 18, 250 - 18 = 232 eta 18/250 = %7,20.
# OHARRA kasu honetarako enuntziatuak emandako etiketa da.

# %%
import json
import os
from decimal import Decimal

FREE_MODELS = (
    "nvidia/nemotron-3-ultra-550b-a55b:free",
    "google/gemma-4-31b-it:free",
)
REPORT = (
    "CNC-Torneoa-04: goizean 180 pieza egin dira eta 9 akastun daude. "
    "Arratsaldean 70 pieza berri egin dira; kaxako 11 pieza akastunetatik "
    "2 atzoko probakoak dira. Olio-presioa baxua da eta tenperatura 82 °C da."
)
EXPECTED = {
    "makina": "CNC-Torneoa-04",
    "ekoizpena": 250,
    "akastunak": 18,
    "pieza_onak": 232,
    "akats_tasa_pct": Decimal("7.20"),
    "egoera": "OHARRA",
}


# %%
def report_chain(model):
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.prompts import ChatPromptTemplate

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                (
                    "Itzuli JSON objektu bakarra, markdown blokerik eta azalpenik gabe. "
                    "Erabili gako hauek: makina (testua), ekoizpena (osokoa), "
                    "akastunak (osokoa), pieza_onak (osokoa), akats_tasa_pct (zenbakia), "
                    "egoera (testua). Batu egun bereko bi txandak. Baztertu aurreko "
                    "loteetako akastunak. Kalkulatu pieza onak eta akatsen ehunekoa, "
                    "bi hamartarrekin. Ariketa honetan, olio-presio baxua agertzen "
                    "bada, erabili OHARRA egoera."
                ),
            ),
            ("user", "{txostena}"),
        ]
    )
    return prompt | model | StrOutputParser()


def validate_report(raw_response):
    def unique_keys(pairs):
        values = {}
        for key, value in pairs:
            if key in values:
                raise ValueError(f"Gako errepikatua: {key}")
            values[key] = value
        return values

    data = json.loads(raw_response, parse_float=Decimal, object_pairs_hook=unique_keys)
    if not isinstance(data, dict) or data.keys() != EXPECTED.keys():
        raise ValueError("JSONaren gakoak ez datoz bat enuntziatuarekin")
    for key, expected in EXPECTED.items():
        value = data[key]
        if type(value) is not type(expected) or value != expected:
            raise ValueError(f"{key}: {value!r} jaso da, {expected!r} espero zen")
    return data


# %%
def local_check():
    """Egiaztatu katea eta balidatzailea test-erantzun batekin, sarerik gabe."""
    from langchain_core.runnables import RunnableLambda

    fixture = (
        '{"makina":"CNC-Torneoa-04","ekoizpena":250,"akastunak":18,'
        '"pieza_onak":232,"akats_tasa_pct":7.20,"egoera":"OHARRA"}'
    )

    def example_response(prompt):
        assert prompt.to_messages()[-1].content == REPORT
        return fixture

    response = report_chain(RunnableLambda(example_response)).invoke(
        {"txostena": REPORT}
    )
    assert validate_report(response) == EXPECTED
    for invalid in (
        f"```json\n{fixture}\n```",
        fixture.replace('"pieza_onak":232', '"pieza_onak":230'),
        fixture.replace('"akats_tasa_pct":7.20', '"akats_tasa_pct":"7.20%"'),
        fixture.replace('"akastunak":18', '"akastunak":20,"akastunak":18'),
    ):
        try:
            validate_report(invalid)
        except ValueError:
            continue
        raise AssertionError("Balio okerra onartu da")

    print("Tokiko proba (fixture): JSON zuzena onartua eta 4 oker baztertuak.")
    print("Espero den emaitza:", response)


def run_openrouter(model_name):
    from langchain_openrouter import ChatOpenRouter

    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise SystemExit("OPENROUTER_API_KEY ez dago ezarrita")
    model = ChatOpenRouter(
        model=model_name,
        api_key=api_key,
        temperature=0,
        timeout=60_000,
        max_retries=0,
    )
    response = report_chain(model).invoke({"txostena": REPORT})
    validate_report(response)
    print("OpenRouter:", model_name)
    print(response)


def main():
    import argparse

    parser = argparse.ArgumentParser(description="GenAI · 5.3")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--local-check", action="store_true")
    mode.add_argument("--openrouter", choices=FREE_MODELS)
    args = parser.parse_args()
    if args.local_check:
        local_check()
    else:
        run_openrouter(args.openrouter)


if __name__ == "__main__":
    main()

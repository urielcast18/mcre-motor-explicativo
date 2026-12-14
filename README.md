**English** | [Español](README.es.md)

# MCRE · Motor Cognitivo de Razonamiento Explicativo

I put this exercise together around a simple problem: we often decide why something happened before checking what we actually know. MCRE gives you nine questions to sort that out. You start with the observation, consider alternatives, and write down what evidence would make you change your explanation.

Suppose a plant wilts even though you water it. Watering it more might seem like the obvious answer, but first check whether the soil is dry or already soaked, and whether the pot drains. The point is to pick a check that helps distinguish the explanations.

## Try it

Use Python 3. No account, API key, or extra package is needed.

```sh
python3 mcre_cli.py --lang en --topic "A watered plant wilts" --output worksheet.md
python3 -m unittest -v
```

The worksheet takes you through observation, decomposition, context, relationships, tensions, possible mechanisms, a provisional explanation, checking evidence, and revision. Add `--blank` if you only want the questions.

This is the first educational version. It records your answers in Markdown; it does not generate explanations, verify evidence, or send data anywhere. If a question is unclear or a translation needs work, open an issue with a fictional example.

[MIT license](LICENSE)

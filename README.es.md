[English](README.md) | **Español**

# MCRE · Motor Cognitivo de Razonamiento Explicativo

Armé este ejercicio porque a veces damos por hecho por qué pasó algo antes de revisar qué sabemos. El MCRE te guía con nueve preguntas: empezás por lo que observaste, considerás otras explicaciones y dejás por escrito qué evidencia te haría cambiar de idea.

Por ejemplo, una planta se marchita aunque la regás. Podría parecer que necesita más agua, pero antes revisá si la tierra está seca o encharcada y si la maceta drena. Lo importante es elegir una comprobación que ayude a distinguir las explicaciones.

## Probalo

Necesitás Python 3. No hace falta una cuenta, una clave de API ni instalar paquetes.

```sh
python3 mcre_cli.py --lang es --topic "Una planta regada se marchita" --output hoja.md
python3 -m unittest -v
```

La hoja te lleva por nueve pasos: observar, descomponer, contextualizar, relacionar, detectar tensiones, plantear mecanismos, integrar una explicación provisional, contrastarla con evidencia y revisar lo que haga falta. Agregá `--blank` si solo querés las preguntas.

Esta es la primera versión educativa. Guarda tus respuestas en Markdown; no genera explicaciones, no verifica evidencia ni envía datos. Si una pregunta no se entiende o una traducción se puede mejorar, abrí un issue con un ejemplo ficticio.

[Licencia MIT](LICENSE)

Ejecuta `PlayGame.main()` desde el IDE (clic derecho → Run). Observa:
- ¿Qué tipos de mensajes aparecen en consola?
  Aparecen mensajes de preparación (añadir jugador, cantidad de jugadores), mensajes de estado de turno (jugador actual, valor del dado lanzado), la nueva ubicación del jugador y la categoría correspondiente, el texto de la pregunta según la categoría, mensajes pidiendo validación ("[y/n]"), si la respuesta fue correcta o no, y el número de monedas obtenidas.

- ¿Qué secuencia tiene un turno de juego?
  1. Se anuncia el jugador actual y su tirada de dado.
  2. Si está en la caja de penalización, se verifica si sale (tirada impar). Si sale, se mueve; si no, pierde el turno.
  3. Si no está en la caja, simplemente se mueve.
  4. Se muestra la nueva ubicación y la categoría de la casilla.
  5. Se le formula una pregunta de esa categoría.
  6. El jugador responde (se ingresa `y` o `n`).
  7. Se evalúa la respuesta: si es correcta suma moneda y se revisa si ganó, si es incorrecta se va a la caja de penalización.

- ¿Cuándo termina la partida?
  La partida termina cuando, tras responder correctamente, un jugador alcanza exactamente 6 monedas ("Gold Coins"). En ese momento se imprime ">> Game won!" y el bucle finaliza.
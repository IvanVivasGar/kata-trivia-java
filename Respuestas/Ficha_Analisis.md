# Ficha de Análisis de Game.java

**1. Nombra al menos 5 "olores de código" (code smells) que identifiques en `Game.java`:**
1. **Arrays Paralelos:** El uso de arreglos `players`, `positions`, `coins` e `inPenaltyBox` indexados por `currentPlayer` en lugar de una clase `Player`.
2. **Números Mágicos:** El uso de constantes sin nombre como `12` para el límite del tablero, o `6` para la cantidad de monedas necesarias para ganar.
3. **Código Duplicado:** La lógica para calcular el avance de la casilla (`positions[currentPlayer] = positions[...] + roll; if (positions[...] > 12) ...`) está repetida dos veces.
4. **Nombres Engañosos / Poco Intuitivos:** Las variables de arreglos como `places` (en lugar de `positions`), `purses` (monedas), y métodos como `isPlayable()` que realmente verifican si hay jugadores suficientes.
5. **Métodos Largos y Complejos:** El método `roll()` hace demasiadas cosas; maneja la lógica de salir de la caja, avanzar, verificar límites e imprimir preguntas, violando la legibilidad.

**2. Nombra al menos 2 responsabilidades (conceptos del dominio) que actualmente están mezcladas en `Game.java` y que podrían ser extraídas a sus propias clases:**
- **El Jugador (`Player`):** Toda la información de un jugador (su nombre, monedas, ubicación y estado de penalidad) debería pertenecer a un objeto que las cohesione.
- **El Mazo de Preguntas (`QuestionDeck`):** La inicialización de listas (`popQuestions`, `scienceQuestions`, etc.), el despachar una pregunta y la validación de categorías no es lógica del juego en sí, es lógica de un administrador de preguntas.

**3. Busca un typo en la salida por consola (un error de escritura en inglés). ¿Cuál es?**
- En el método `handleCorrectAnswer()`, en la rama en la que un jugador que no está en la caja responde correctamente, se imprime el typo: `System.out.println("Answer was corrent!!!!");` en lugar de `correct`.

**4. Revisa la lógica del método `roll()` cuando el jugador está en la "penalty box". Hay un "bug silencioso" que el Golden Master te protegerá de romper, pero que debes arreglar después. ¿Puedes identificar qué variable de estado nunca se reinicia correctamente?**
- Cuando un jugador tira un número impar y se le permite salir de la penalización, se enciende el flag `isGettingOutOfPenaltyBox = true`. Sin embargo, si responde de manera correcta, su bandera real persistente `inPenaltyBox[currentPlayer]` **nunca** se vuelve a setear a `false`. Esto provoca que el juego crea que el jugador siempre se encuentra dentro de la caja para turnos futuros.

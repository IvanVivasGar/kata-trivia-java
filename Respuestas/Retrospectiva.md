# Retrospectiva (Paso 4.1)

### Sobre el Golden Master
**¿En qué momento te sentiste seguro?**
Me sentí seguro desde el primer commit en el que logré un cambio mecánico (como el renombrado de variables y la extracción de constantes) y ejecuté el test sin romper nada. El saber que 10,000 partidas validadas respaldaban mis cambios me dio la confianza para empezar a extraer clases.

**¿Qué no pudo detectar?**
El Golden Master no puede detectar bugs lógicos que ya existían desde el principio en el código original. Como el test compara el código refactorizado con el original, si el original está roto, exige que el nuevo también reproduzca exactamente ese mismo error.

**¿Por qué no escribir unit tests durante la refactorización?**
Porque el código original es extremadamente difícil de testear a nivel unitario. Tratar de hacer tests unitarios antes de refactorizar habría resultado en tests frágiles acoplados a la estructura, no al comportamiento real.

### Sobre la refactorización
**¿Qué olor fue el más difícil?**
El olor más difícil fue la desentrañar las responsabilidades de la clase monolítica `Game`, especialmente eliminar los arrays paralelos. Requería extraer el concepto oculto del "Jugador", algo que afectaba prácticamente a cada línea del método principal `roll()`.

**¿Cuántas veces falló el test?**
Falló fundamentalmente cuando empezamos a alterar el comportamiento a propósito. Al corregir esto en `Game.java`, se rompió la paridad con `GameOld.java`, lo que obligó a "arreglar el oráculo" para que ambos produjeran el resultado correcto. También falla intencionalmente al introducir la categoría "Geography", dado que el oráculo original no contemplaba esta característica.

**¿Qué cambio manual fue el más arriesgado?**
El reemplazo de la lógica que avanzaba la posición y la asignación modular de la categoría. Cambiar un conjunto anidado de `ifs` por una operación matemática (módulo) es propenso a errores "off-by-one". Fue crucial el Golden Master para validar que los límites funcionaban exactamente igual.

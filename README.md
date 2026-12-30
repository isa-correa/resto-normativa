# Resto de normativa (Bloque III) · C1 AGE

Exámenes tipo test con todas las respuestas explicadas. Cuatro acordeones: Ley 40/2015 (LRJSP), Ley 29/1998 (LJCA), Fuentes del Derecho e Igualdad, discapacidad y dependencia (Tema 7), este último con un bloque por ley (LO 3/2007, LO 1/2004, Ley 39/2006, RDL 1/2013, Ley 15/2022, Ley 4/2023 y Ley 3/2024).

La Ley 39/2015 está en el repo `ley-39` y Contratos y subvenciones en `contratos-subvenciones`. Los tres siguen el reparto del Bloque III del aula.

Se publica tal cual en GitHub Pages: no hace falta compilar. Solo hay que subir `index.html`, `css`, `js` y `data`.

## Añadir o actualizar preguntas

1. Las preguntas están en `tools/preguntas.json` y las respuestas razonadas en `tools/respuestas/*.json`, por id (método en `tools/trabajo/INSTRUCCIONES.md`). Una pregunta repetida hereda la respuesta de la primera.
2. `python3 tools/construir.py` valida y genera `data/ley40.js`, `data/jca.js`, `data/fuentes.js` y `data/igualdad.js`. Solo entran las preguntas con respuesta.
3. Sube el número `?v=` en `index.html` cuando cambien los datos, para que el móvil no use la versión antigua.

Los datos de cada persona se guardan en el navegador con claves `resto-*`, para no mezclarse con `ley-39` (`test-c1-*`) ni con contratos (`contratos-*`), que se publican en el mismo dominio. La primera vez que se abre, copia el progreso que hubiera en `ley-39` (solo cuentan las preguntas de este repo).

El reparto del Tema 7 por ley lo hace `tools/resto/desglose.py` a partir del test o del artículo citado.

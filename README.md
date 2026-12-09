# Taller Semana 11: Auditoría Forense con Git

        ## Contexto del Incidente
        Alguien del equipo integró código generado por IA sin auditar el `git diff` y las pruebas automatizadas empezaron a fallar en producción.

        ## Misión del Equipo (En parejas)
        1. Inspeccionen el historial con `git log --oneline --graph --all`.
        2. Ejecuten `pytest` para observar qué pruebas fallan.
        3. Usen `git diff` o `git show <hash>` para identificar **en qué commit exacto** se dañó la lógica de negocio y qué errores introdujo la IA.
        4. Creen una rama `fix/auditoria-carrito` a partir de `main`.
        5. Corrijan el código sin romper las funcionalidades válidas y verifiquen que `pytest` pase al 100%.
        6. Hagan commits atómicos explicando qué corrigieron y fusionen su rama en `main`.

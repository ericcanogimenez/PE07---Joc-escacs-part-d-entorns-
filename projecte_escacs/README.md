# Joc d'Escacs en Python

Aquest projecte és una implementació amigable d'un joc d'escacs per a la consola, dissenyat per ser fàcil d'entendre i mantenir.

## Estructura del Projecte
*   "main.py": El fitxer principal que conte la loogica del joc, el tauler i les regles de moviment de les peçes.
*   "test_escacs.py": Proves automatitzades per validar el correcte funcionament de les peçes (Peó i Cavall).
*   "README.md": Documentació del projecte.

## Com Executar el Joc
Per jugar, nomes cal executar el fitxer principal amb Python:
```
python3 main.py
```

## Com Executar els Tests
Aquest projecte utilitza "pytest" per a les proves automatitzades. Per executar-les:
```
pytest test_escacs.py
```

## Decisions de Disseny
*   **Modularitat**: S'han separat les validacions de cada peça en funcions independents per facilitar la lectura.
*   **Interfície**: S'utilitza un sistema de coordenades estàndard (A-H per columnes, 1-8 per files).
*   **Estil**: S'ha mantingut un estil de programació proper i amigable, evitant complexitats innecessàries però assegurant la robustesa del codi.

## Autoria
Fet per Eric Cano.
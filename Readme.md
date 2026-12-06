# Promoción en el menú de un restaurante – Fase 5 (Evaluación Final POA)

Curso: Fundamentos de Programación (213022) – UNAD
Estudiante: Dumar Johan Porras Millán – Grupo 213022_1007

## Problema

Un restaurante guarda su menú en una matriz con el formato `[Nombre del producto, Categoría, Precio base]`.
El programa aplica un **15 % de descuento** a los productos que:

- pertenecen a la categoría objetivo (`"Plato fuerte"`), **y**
- tienen un precio base **mayor** al umbral (`$ 30.000`).

Si no se cumplen las dos condiciones, se conserva el precio base.

## Estructura del programa

| Elemento | Descripción |
|---|---|
| `CATEGORIA_OBJETIVO`, `UMBRAL_PRECIO`, `PORCENTAJE_DESCUENTO` | Constantes de la promoción |
| `menu` | Matriz con 9 productos de 4 categorías |
| `aplica_promocion()` | Evalúa la condición compuesta (categoría **and** precio > umbral) |
| `calcular_precio_final()` | Devuelve el precio con o sin descuento |
| `mostrar_informe()` | Recorre la matriz con un ciclo `for` e imprime el informe |

## Ejecución

```bash
python promocion_menu.py
```

Requiere Python 3.8 o superior. No usa librerías externas.

## Resultado esperado

Dos productos con promoción (Bandeja paisa: $ 38.000 → $ 32.300; Ajiaco santafereño: $ 32.000 → $ 27.200) y un ahorro total de $ 10.500.

# Guía de impresión de los tableros

Los tableros se exportan desde la app (pestaña **Tableros › Exportar PDF**) o con el script
[`tools/tableros/tableros.py`](../tools/tableros/tableros.py). Ambos generan las mismas dos variantes.

## Imprenta (Carta con rebase)

- La página mide **221.9 × 285.4 mm**: tamaño Carta más 3 mm de rebase por lado. El área de corte está definida en el PDF (TrimBox).
- Pide al 100 % (tamaño real), en **Opalina blanca** o cartulina, a una cara y a color.
- Pide el **corte a tamaño Carta** (215.9 × 279.4 mm). Las cartas quedan a 5 mm del corte.

## En casa (Carta o A4)

- La página mide exactamente Carta (o A4 desde la app), con un margen blanco de 6.35 mm que cabe en el área imprimible de casi cualquier impresora de inyección de tinta.
- Si el papel es grueso, usa la **bandeja trasera**.
- En el controlador:
  - **Tipo de papel:** papel fotográfico mate (o "otro papel grueso").
  - **Calidad:** alta.
  - **Escala:** 100 % / tamaño real. No uses "Ajustar a página".
  - **Sin bordes:** desactivado.
- Imprime **una hoja de prueba** antes de usar todo el papel.

## Cartas para recortar

Desde la app puedes exportar también las cartas (9 por hoja con una línea gris de corte), útiles si el cantor prefiere cartas físicas.

## Verificar el reparto

El script deja `Loteria_Tableros_Lista.txt` con las cartas de cada tabla, fila por fila. Al generar, comprueba que:

- todas las tablas sean distintas;
- cada carta aparezca un número parejo de veces (la diferencia máxima es 1);
- dos tablas compartan como máximo la mitad de sus casillas.

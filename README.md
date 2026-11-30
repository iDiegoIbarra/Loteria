# Lotería 🎴

**Crea tu propia lotería mexicana** con fotos, dibujos o cualquier imagen, juega con ella en el teléfono o la tablet e imprime los tableros para tus invitados.

La app convierte cada imagen en una carta con el estilo clásico de la lotería: marco de color, marco crema, zigzag, número y leyenda. Los colores salen de la propia imagen, la baraja se reparte en tableros únicos y, a la hora de jugar, el cantor muestra cada carta en grande.

> Las cartas de este README son una **baraja de ejemplo** (el gallo, la luna, el sol…) generada con [`tools/baraja_ejemplo.py`](tools/baraja_ejemplo.py). La idea es que hagas **tu propia baraja**: tu familia, tus mascotas, tu salón de clases o los chistes locales de tu fiesta.

![Baraja de ejemplo](docs/images/baraja-ejemplo.png)

---

## Qué hace

| Paso | En la app |
|---|---|
| **1. Crea un juego** | Cada juego (baraja) tiene sus propias cartas y tableros: "Navidad familiar", "Cumpleaños de Lara", "Clase de 3.º B"… |
| **2. Crea tus cartas** | Elige una o varias imágenes de tu galería. Cada una entra al molde de la carta con colores automáticos; ajústala con los dedos y escribe la leyenda. |
| **3. Genera los tableros** | La app reparte las cartas en tableros 4×4 o 3×3 únicos y te avisa si te faltan cartas. |
| **4. Imprime** | Exporta un PDF de tableros y de cartas para imprimir en casa (Carta o A4) o en imprenta (con rebase). |
| **5. Juega** | El cantor baraja y muestra cada carta en pantalla completa, con contador "12 / 54" y la pantalla siempre encendida. |

| Inicio | Detalle del juego |
|---|---|
| ![Inicio](docs/images/v2-inicio.png) | ![Cartas, selección, faltantes, tableros y ajustes](docs/images/v2-detalle.png) |

### Editor de cartas

![Editor en teléfono y tablet](docs/images/v2-editor.png)

- **Molde clásico:** marco exterior, marco interior crema y zigzag ondulado, igual que una carta de lotería impresa.
- **Colores automáticos** a partir de la paleta de la imagen: el exterior toma el color dominante y el zigzag un secundario suavizado. El número y la leyenda van en blanco o negro según el contraste.
- **Gestos:** pellizca para cambiar el tamaño y arrastra para mover la imagen dentro del zigzag. Una **guía rosa** aparece, y la imagen se ajusta, al quedar centrada en X o en Y.
- **Colores a tu gusto** para cada elemento: paleta de la imagen, colores de Lotería o selector libre (rueda, brillo y HEX).
- **Leyenda** en mayúsculas, centrada, hasta 2 líneas, con tamaño automático (tipografía Lexend).
- **Varias imágenes a la vez:** trabaja en cola ("Carta 3 de 20") y guarda todas juntas.
- **Consejo:** las imágenes PNG con fondo transparente quedan sobre el zigzag como en las cartas tradicionales; la app lo recuerda si la imagen tiene fondo.
- En **tablet u horizontal**, la carta va a la izquierda y las capas a la derecha.

### Juegos y tableros

- **Mínimo de cartas:** se calcula con el mismo generador de tableros (tableros distintos, reparto parejo y dos tableros que comparten como máximo la mitad de sus casillas). Por ejemplo, 24 tableros 4×4 necesitan **36 cartas**. Si faltan, un aviso indica cuántas.
- **Rebarajar:** al añadir o eliminar cartas, o al cambiar el número o el tamaño de los tableros, la app avisa que los tableros se generarán de nuevo. Editar el diseño de una carta no rebaraja.
- **Visor de tableros:** desliza entre tablas y pellizca para acercar.
- **Exportar PDF** con Compartir: tableros, cartas (9 por hoja, con línea de corte) o ambos; **casa Carta**, **casa A4** o **imprenta Carta** con 3 mm de rebase.

### Jugar

![Juego en teléfono](docs/images/comp-juego.png)

- Baraja **Fisher–Yates** y **una carta por gesto**, para que un deslizamiento rápido nunca se salte una carta.
- Carta completa sobre fondo oscuro, **pantalla siempre encendida** y contador con barra de avance.
- **Reiniciar** vuelve a barajar; **Salir** pide confirmación. Al pasar de la última carta aparece "Se acabaron las cartas".
- El mazo y la carta actual **sobreviven a rotaciones y al cierre del proceso**.
- En la tablet en vertical la carta ocupa casi todo el ancho, ideal para que todos la vean desde el lugar del cantor.

![Tablet](docs/images/comp-tablet.png)

---

## Contenido del repositorio

| Carpeta | Qué hay |
|---|---|
| [`android/`](android) | La app: Kotlin + Jetpack Compose (Material 3), una sola Activity |
| [`cards/ejemplo/`](cards/ejemplo) | Baraja de ejemplo de 24 cartas (750 × 1063 px) |
| [`tools/baraja_ejemplo.py`](tools/baraja_ejemplo.py) | Dibuja la baraja de ejemplo con el mismo molde que el editor |
| [`tools/tableros/`](tools/tableros) | Generador de tableros en PDF desde una carpeta de cartas |
| [`tools/cards_tool.py`](tools/cards_tool.py) | Limpia cartas capturadas de pantalla (marco negro, tamaños distintos) y las normaliza |
| [`design/comps/`](design/comps) | Comps en HTML: v1 (galería y juego) y v2 (juegos, editor, tableros) |
| [`docs/`](docs) | Contexto del producto, sistema de diseño, guía de impresión e imágenes |

### Arquitectura

```
android/app/src/main/java/com/diegoibarra/loteria/
├── MainActivity.kt          # Una sola Activity; rutas Inicio · Juego · Editor · Visor · Jugar
├── LoteriaViewModel.kt      # Navegación, selección, mínimo de cartas, mazo (SavedStateHandle), exportar
├── EditorViewModel.kt       # Cola de cartas en edición, imagen actual, aviso de PNG
├── data/
│   ├── Models.kt            # Game, CardSpec, CardDesign (JSON con kotlinx.serialization)
│   ├── GameRepository.kt    # games.json + games/<juego>/{src,render}; migración desde la v1
│   └── Boards.kt            # Reparto balanceado de tableros y cálculo del mínimo de cartas
├── render/
│   ├── CardTemplate.kt      # Molde de la carta, leyenda, número, colores con Palette
│   └── PdfExporter.kt       # PDF de tableros y cartas (casa Carta/A4, imprenta con rebase)
└── ui/
    ├── HomeScreen.kt        # Lista de juegos y "Nuevo juego"
    ├── GameDetailScreen.kt  # Cartas · Tableros · Ajustes, selección, avisos, exportar
    ├── EditorScreen.kt      # Editor (teléfono: vista previa y panel; tablet: dos paneles)
    ├── ColorPicker.kt       # Rueda, brillo y HEX
    ├── BoardViewerScreen.kt # Visor de tableros con zoom
    ├── GameScreen.kt        # Jugar: contador, pager, diálogos de salir y de fin
    ├── Common.kt            # Muro con scroll, barra inferior, aviso ámbar, tablero, carta con número
    ├── Components.kt        # Papel picado, botones píldora, diálogo One UI al pie
    └── theme/Theme.kt       # Colores y tema Material 3
```

Todo se guarda en el almacenamiento privado de la app: sin cuentas, sin red y sin permisos de almacenamiento (las imágenes llegan por el Photo Picker nativo).

### Versiones

| Componente | Versión |
|---|---|
| Android Gradle Plugin | 9.5.2 |
| Gradle | 9.8.2 |
| Kotlin | 2.4.21 |
| Compose BOM | 2026.09.00 |
| Coil | 3.6.3 |
| kotlinx.serialization | 1.13.0 |
| Palette | 1.1.0 |
| compileSdk / targetSdk / minSdk | 37 / 37 / 26 |
| JDK | 17+ (el JBR de Android Studio sirve) |

Compatibles con **Android Studio Rabbit 2 (2026.2.2)**.

---

## Instalar

**APK:** descárgalo de [Releases](https://github.com/iDiegoIbarra/Loteria/releases). Cada etiqueta `v*` lo genera con GitHub Actions.

**Compilar:**

```powershell
cd android
$env:JAVA_HOME = "C:\Program Files\Android\Android Studio\jbr"   # o cualquier JDK 17+
.\gradlew.bat testDebugUnitTest assembleDebug   # pruebas y APK en app/build/outputs/apk/debug/
.\gradlew.bat installDebug                      # instala en el dispositivo conectado
```

Con Android Studio: *File › Open* → carpeta `android/` → ▶ *Run*.

**Conectar un Galaxy:** activa *Opciones de desarrollador* y *Depuración USB*, conecta un cable USB-C de datos, elige *Transferir archivos* y acepta "¿Permitir depuración USB?". Comprueba con `adb devices`.

**Probar con la baraja de ejemplo:**

```powershell
adb push cards/ejemplo/. /sdcard/Pictures/LoteriaEjemplo/
```

## Herramientas

### Baraja de ejemplo

```powershell
pip install pillow
python tools/baraja_ejemplo.py          # -> cards/ejemplo/Loteria_01.jpg … Loteria_24.jpg
```

### Tableros en PDF

Generan tableros únicos para cualquier carpeta de cartas, con el mismo reparto que la app.

```powershell
pip install reportlab pillow
python tools/tableros/tableros.py --cards cards/ejemplo --boards 12 --side 3
python tools/tableros/tableros.py --cards C:\mis\cartas --boards 24 --side 4 --out salida
```

Salen dos PDF tamaño Carta (casa e imprenta con 3 mm de rebase) y una lista de las cartas de cada tabla. Las indicaciones de impresión están en [`docs/IMPRESION.md`](docs/IMPRESION.md).

![Tableros de ejemplo](docs/images/tablas-ejemplo.png)

### Limpiar cartas capturadas de pantalla

Si tus cartas vienen de capturas con marco negro y tamaños distintos, [`tools/cards_tool.py`](tools/cards_tool.py) detecta el área de cada carta, quita el marco y las deja todas a 1500 × 2125 px sin deformarlas.

```powershell
pip install pillow numpy
# Pon las capturas en cards/source/ (no se versionan)
python tools/cards_tool.py build        # -> cards/normalized/ y build/Cards_normalizadas.zip
```

## Diseño

Diseñada con la skill **[Impeccable](https://impeccable.style)** sobre la guía de **Samsung One UI**: zona de visualización arriba e interacción abajo, diálogos al pie, márgenes de 24 dp, esquinas muy redondeadas y modo selección con pulsación larga. Lleva un muro rosa mexicano con papel picado como carácter festivo.

Detalles en [`docs/DESIGN.md`](docs/DESIGN.md) y contexto en [`docs/PRODUCT.md`](docs/PRODUCT.md). Para ver los comps, sirve el repo con `python -m http.server 8000` y abre `http://localhost:8000/design/comps/v2-juegos-editor.html`.

![Galería v1](docs/images/comp-galeria.png)

## Cambios

- **v2 — Juegos y editor de cartas:** varios juegos con sus cartas y tableros; editor con molde clásico, colores automáticos, gestos y guías; mínimo de cartas; visor de tableros; exportación PDF; migración desde la v1.
- **v1 — Presentador:** galería de imágenes, juego con baraja Fisher–Yates, tableros en PDF desde scripts.

## Licencia

- Código y baraja de ejemplo: [MIT](LICENSE) © 2026 Diego Ibarra.
- Tipografías **Roboto** y **Lexend**: [SIL Open Font License 1.1](licenses/).
- Íconos de interfaz basados en **Material Icons** (Google), bajo Apache 2.0.

Las cartas que crees en la app son tuyas: viven solo en tu dispositivo.

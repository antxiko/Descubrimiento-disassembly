# Por dentro

## Empezar

Este repositorio no trae el juego. Trae el **desensamblado comentado** de *El
Descubrimiento de America* (Gema Software / OMK Software, 1987) y las
herramientas que lo reproducen.

### Lo que hace falta

- La cinta, 66.371 bytes exactos, en la raiz y con el nombre
  `descubrimiento.cas`. Su sha256 es
  `ac7b780000c2b92f0cbbd89f9ee36e741beb88a41261920680235e84b1c53077`.
- `pasmo` en el PATH.
- Python 3.
- `make`.

### La comprobacion que decide

    make                # extrae, traza, monta, reensambla, verifica y prueba

Termina con esto, y es lo unico que hay que mirar:

    OK: la cinta entera se reproduce byte a byte

Significa que los **cinco** listados de `src/`, ensamblados y vueltos a
envolver con las cabeceras y los centinelas del formato `.cas`, devuelven los
mismos 66.371 bytes. Si eso falla, todo lo demas sobra.

### Por que son cinco listados

Porque la cinta no trae un programa, trae **dos**, y los dos ocupan **las mismas
direcciones**. No hay un solo mapa de memoria que desensamblar: hay tres.

| listado | direcciones | bytes | que es |
|---|---|---|---|
| `carga` | 0xC000-0xD3DF | 5.088 | el cargador, que sobrevive a los dos programas |
| `p1bajo` | 0x4000-0x63FF | 9.216 | primera parte, el programa |
| `p1alto` | 0x8000-0xD2FF | 21.248 | primera parte, los graficos |
| `p2bajo` | 0x4000-0x63FF | 9.216 | segunda parte, el programa |
| `p2alto` | 0x8000-0xD2FF | 21.248 | segunda parte, los graficos |

Los dos listados `alto` no llevan **ni una instruccion**: son datos de punta a
punta.

### Lo que cada orden hace

| orden | que hace |
|---|---|
| `make extract` | trocea el `.cas` por el centinela y saca los cuatro ficheros |
| `make cuerpos` | monta la imagen de 64 KB tal como queda al cargar cada parte |
| `make trazado` | sigue el flujo desde los puntos de entrada de `src/*.entries` |
| `make listados` | escribe los cinco `.asm` juntando el trazado y las notas |
| `make verify` | ensambla, vuelve a envolver y compara el sha256 con el original |
| `make sanity` | lo que el reensamblado NO cubre (ver abajo) |
| `make test` | los tests |
| `make densidad` | cuanto de los listados esta comentado |
| `make sin_leer` | los bytes que nadie lee, contados desde las propias notas |
| `make imagenes` | dibuja las pantallas y los mapas desde la cinta |
| `make emulador` | carga la cinta en openMSX y coteja RAM y VRAM |
| `make web` | genera estas paginas |

### Por que `verify` no basta

`verify` demuestra que los bytes vuelven a salir, no que se hayan **entendido**.
Un listado en el que todo fuera `db` reensamblaria igual de bien. Por eso hay
cuatro controles mas, y los cuatro tienen que pasar:

- **`check_entradas`**: ningun punto de entrada del trazador cae dentro de un
  rango declarado como datos.
- **`check_trace`**: ninguna zona `.nocode` -lo que la cinta no llega a cargar-
  sale marcada como codigo. Sin esa barrera, un solo destino mal deducido mete
  al trazador en un mar de ceros y lo traza entero como `nop`: cobertura falsa.
- **`check_datos`**: las **103 zonas** de datos declaradas en los `.notes`,
  cruzadas una a una contra el trazado.
- **`presupuesto`**: ni un byte sin dueno. Ahora mismo, **66.016 de 66.016**.

Los 355 bytes que van del total de la cinta a esa cifra son el envoltorio del
`.cas`: seis centinelas de ocho bytes, dos cabeceras de fichero de dieciseis,
los seis de la cabecera BIN, los 256 del cargador BASIC, los dos tercetos de
sincronia y el relleno de alineacion. Ese reparto tambien lo comprueba un test.

### Y el control que no se puede falsear

`make emulador` carga la cinta de verdad en openMSX -un Philips VG-8020, que
hace falta porque el cargador llama a TAPION y TAPIN de la BIOS real- y vuelca
la RAM y la VRAM con el juego en marcha. `tools/coteja.py` compara eso con lo
que dicen los listados. Los resultados estan en
[En el emulador](POR-DENTRO.html).

## La cinta

66.371 bytes, sha256 `ac7b7800...`. Dentro no hay un programa: hay cuatro
ficheros, y dos de ellos son programas enteros que ocupan las mismas
direcciones.

### Los cuatro ficheros

`tools/cas_parse.py` trocea el `.cas` por el centinela de ocho bytes y encuentra
esto:

| # | tipo | nombre | contenido |
|---|---|---|---|
| 00 | ASCII | `DSCRMT` | 256 bytes: una linea de BASIC |
| 02 | BIN | `CARGA ` | 5.088 bytes, 0xC000-0xD3DF, arranca en 0xD302 |
| 04 | sin cabecera | — | 30.472 bytes: la PRIMERA parte |
| 05 | sin cabecera | — | 30.467 bytes: la SEGUNDA parte |

El fichero ASCII es literalmente una linea:

    1 CLEAR 0,57107!:POKE 65535!,168:BLOAD "CAS:",R

`CLEAR 0,57107` deja HIMEM en 0xDF13, y el `POKE 65535,168` escribe 0xA8 en el
registro de subslot de la pagina 3, cosa que solo tiene efecto en maquinas con
el slot expandido.

### Los dos bloques grandes no los lee la BIOS

Los ficheros 04 y 05 **no tienen cabecera**, asi que `BLOAD` no sabria que hacer
con ellos. Los lee a mano el bucle de 0xD369 del cargador, con TAPION y TAPIN,
byte a byte, y los reparte en tres trozos:

- tres bytes de sincronia, `03 02 01`;
- **0x2400 bytes (9.216) a 0x4000-0x63FF**: el programa;
- **0x5300 bytes (21.248) a 0x8000-0xD2FF**: graficos, pantallas y tablas.

3 + 9.216 + 21.248 = **30.467**, que es exactamente el bloque 05. El 04 mide
cinco bytes mas, y son relleno de alineacion del `.cas`, ceros, comprobado.

### El mapa de memoria, que son tres

    0x0000-0x3FFF   ROM del BASIC (de ella se saca la fuente, CGTABL 0x1BBF)
    0x4000-0x63FF   el programa de la parte que este cargada
    0x6400-0x7FFF   sin usar por la cinta
    0x8000-0xD2FF   los graficos de la parte que este cargada
    0xD300-0xD3DF   el cargador, que sobrevive a las dos partes
    0xD3E0-0xFFFF   variables del juego y del sistema

Que **ningun bloque de cinta pase de 0xD2FF** es lo que hace posible todo el
montaje: el cargador se queda vivo en 0xD300-0xD3DF de principio a fin, y por
encima de el hay sitio para los seis bytes que las dos mitades se pasan.

Como el programa se carga en 0x4000, hace falta una maquina con **RAM en la
pagina 1**, es decir 64 KB.

### Los cinco listados

De ese reparto salen los cinco listados del proyecto:

| listado | org | bytes | codigo | datos |
|---|---|---|---|---|
| `carga` | 0xC000 | 5.088 | 210 | 4.878 |
| `p1bajo` | 0x4000 | 9.216 | 8.079 | 1.137 |
| `p1alto` | 0x8000 | 21.248 | 0 | 21.248 |
| `p2bajo` | 0x4000 | 9.216 | 7.215 | 2.001 |
| `p2alto` | 0x8000 | 21.248 | 0 | 21.248 |
| **total** | | **66.016** | **15.504** | **50.512** |

Tres cuartas partes de la cinta son datos. Los dos listados `alto` no tienen ni
una instruccion.

### Donde caen los limites de los datos

Los 103 rangos de datos declarados **no estan puestos a ojo**. En la primera
parte salen de las tres rutinas de volcado del propio juego, que dicen cuantos
bytes de cinta consume cada bloque:

| rutina | consume |
|---|---|
| `vuelca_patrones` (0x4497) | BC bytes |
| `vuelca_comprimido` (0x44CB) | BC de dibujo + BC/8 de color, un byte por baldosa estirado a sus ocho filas con FILVRM |
| `vuelca_con_color` (0x446D) | 2*BC |

Encadenando esas cuentas, el final de cada bloque cae **exactamente** en el
principio del siguiente, desde 0xAB60 hasta 0xC012, sin un solo hueco. Hay un
test que lo comprueba entero.

### Lo que sobra al final de cada bloque

La cinta graba 0x2400 y 0x5300 bytes **pase lo que pase**, pero el programa de
la primera parte acaba en 0x5F9F y el de la segunda en 0x5C3F. Detras se grabo
lo que hubiera en memoria.

En total son **7.564 bytes de 66.016 (11,5 %)** que estan identificados y
contados pero que ninguna instruccion lee. `make sin_leer` los cuenta desde las
propias notas:

| listado | zona | rango | bytes |
|---|---|---|---|
| `carga` | resto de montaje | D3D8-D3DF | 8 |
| `p1bajo` | restos de montaje | 5F9F-5FF7 | 89 |
| `p1bajo` | relleno de bloque | 5FF8-63FF | 1.032 |
| `p1alto` | hueco de sprites | A66D-AAFC | 1.168 |
| `p1alto` | cola de colores de la pantalla de carga | CC56-CFFF | 938 |
| `p1alto` | copia de la pantalla de carga | D000-D2FF | 768 |
| `p2bajo` | restos de montaje | 5C3F-5C79 | 59 |
| `p2bajo` | relleno de bloque | 5C7A-63FF | 1.926 |
| `p2alto` | relleno de bloque | CCD8-D2FF | 1.576 |
| | | **TOTAL** | **7.564** |

Los tres "restos de montaje" -uno por programa, cargador incluido- son una
**copia truncada del propio codigo**, siempre cortada a media instruccion:

| programa | restos | copia de |
|---|---|---|
| `carga` | 0xD3D8-0xD3DF | 0xD358-0xD35F |
| primera parte | 0x5F9F-0x5FF7 | 0x5F1F-0x5F77, 0x80 mas arriba |
| segunda parte | 0x5C42-0x5C79 | 0x5BC2-0x5BF9 |

Las tres se han comprobado byte a byte. No las ejecuta nadie, y parecen un
desliz de la herramienta con la que se montaron los bloques.

Lo que hay en los rellenos, y lo que no se sabe de ellos, esta en
[Preguntas abiertas](CURIOSIDADES.html).

## El codigo

15.504 bytes de codigo repartidos en **733 rutinas con nombre**, y ninguna de
ellas por debajo del liston de comentarios. Pero el codigo esta en tres sitios,
no en uno, y los tres son independientes.

| listado | instrucciones | rutinas | comentado |
|---|---|---|---|
| `carga` | 88 | 9 | 26,1 % |
| `p1bajo` | 3.451 | 371 | 27,2 % |
| `p2bajo` | 3.126 | 353 | 26,3 % |
| **total** | **6.665** | **733** | **26,7 %** |

Los dos listados `alto` no aparecen porque no tienen ni una instruccion.

### El cargador: 88 instrucciones que sobreviven a todo

`carga` es el programa mas pequeno y el mas importante. De sus 5.088 bytes solo
**210 son codigo**; el resto son la pantalla de carga y su fuente.

Su trabajo es el bucle de 0xD369: pone el motor en marcha con TAPION, coge la
sincronia, y luego lee **byte a byte con TAPIN**, sin cabecera y sin BIOS de
ficheros, repartiendo lo que llega en 0x4000 y en 0x8000. Al acabar salta al
codigo recien cargado.

Vive en 0xD300-0xD3DF, que es **por encima de donde llega cualquier bloque de
cinta**, y por eso sigue en pie cuando el juego ya esta corriendo. Los dos bytes
de 0xD300 no son codigo sino la direccion de ese bucle, y la primera parte los
usa para volver:

    5CC2  ld hl,(0xD300)
    5CC5  push hl
    5CC6  ret

### Las tres rutinas que suben graficos

Todo lo que se ve pasa por una de estas tres, y cada una consume la cinta a un
ritmo distinto:

| rutina | consume | que hace |
|---|---|---|
| `vuelca_patrones` (0x4497) | BC | sube dibujo, sin tocar el color |
| `vuelca_comprimido` (0x44CB) | BC + BC/8 | sube dibujo y luego **un byte de color por baldosa**, estirado a sus ocho filas con FILVRM |
| `vuelca_con_color` (0x446D) | 2*BC | sube dibujo y la tabla de color completa |

Ese `BC/8` de la del medio es la compresion de color del juego: en vez de ocho
bytes por baldosa, uno. Es tambien lo que permite cerrar los limites de los
datos sin ponerlos a ojo -ver [La cinta](POR-DENTRO.html)-.

### La musica va colgada del gancho de teclado, y solo en la primera parte

La primera parte instala un `JP` en H.KEYI (0xFD9F) apuntando a 0x4046: la
musica suena en cada interrupcion de barrido, **antes de que la BIOS lea el
teclado**.

El estado son catorce bytes seguidos, 0xF8CB-0xF8D8, con **tres bytes por
canal** -puntero de partitura y duracion-. Por eso el cursor de 0x4181 avanza de
tres en tres y la misma rutina sirve para los tres canales sin una sola tabla.
Hay dieciseis melodias indexadas en 0xCB95.

La segunda parte **no instala nada**: escribe el PSG directamente desde el bucle
principal, en 0x5213. Comprobado buscando escrituras a 0xFD9A y 0xFD9F en todo
el codigo trazado: no hay ninguna.

### Un marcador dentro de los propios patrones

El arranque de la primera parte hace:

    420A  ld a,(0xC103)
    420D  cp 8
    420F  call nz, voltea_los_patrones

0xC103 **no es una variable**: es un byte de la tabla de patrones, usado como
marca para no voltear dos veces los mismos dibujos. La rutina de 0x561D
invierte el orden de los bits de cada byte entre 0xC102 y 0xC138, que es como el
juego consigue el dibujo espejo sin gastar mas cinta.

El mismo truco esta en los sprites: la rutina de 0x4B1E los voltea **en
memoria** para dibujar al muneco mirando al otro lado. Se ve en la maquina: de
los 21.248 bytes del trozo alto de la primera parte, openMSX solo encuentra 45
pisados, y son exactamente esos sprites (0x9E05-0x9E53) mas una baldosa que
retoca el arranque (0x915B).

### Como se dibuja la pantalla ancha

La pantalla 7 de la primera parte y todo el barco de la segunda salen del mismo
tipo de bucle: un mapa mas ancho que la pantalla, del que se recorta una ventana.

Lo que dice cual es el ancho **no es una constante en ninguna tabla**: es el
paso entre filas del propio bucle. En el mapa del barco, el bucle de 0x4285 suma
**0x80** por fila, y eso es lo que fija las 128 baldosas de ancho. Si estuviera
mal leido, el cotejo de la ventana contra la VRAM del emulador saldria a
cientos de diferencias; sale a **cero** en las 768 baldosas.

### Los textos, con la fuente prestada de la ROM

Hay tres bloques de cadenas, y solo tres:

| donde | que |
|---|---|
| 0x8200 | la presentacion, nueve lineas ya partidas a diecinueve columnas |
| 0xC28A | once rotulos de pantalla |
| 0xCBF2 | cinco desastres de la travesia, de 22 caracteres y sin terminador |

Todos se dibujan con la fuente de la ROM del BASIC (CGTABL, 0x1BBF), copiada
baldosa a baldosa a la tabla de patrones: la cinta no gasta un solo byte en un
alfabeto para el juego.

El unico texto que **no** usa esa fuente es el de la pantalla de carga, que va en
baldosas propias y ni siquiera en ASCII. Eso esta contado en
[Hallazgos](CURIOSIDADES.html).

## En el emulador

Leer el binario no basta. Este juego se ha **cargado de verdad** en openMSX, y
la RAM y la VRAM con el juego en marcha se han comparado byte a byte con lo que
dicen los listados.

### Como se hace

    make emulador

`tools/omsx_carga.tcl` y `tools/omsx_parte2.tcl` cargan la cinta en un **Philips
VG-8020**, que es un MSX1 con ROM real. La maquina real hace falta: el cargador
llama a TAPION y TAPIN de la BIOS, asi que sin ROM no hay carga. Los guiones
dejan en `work/omsx` los volcados de RAM y VRAM, y `tools/coteja.py` los compara
con los listados.

Tarda unos minutos: son 36 y 66 KB de cinta a 1200 baudios, aunque emulados a
toda velocidad.

### Que sale

    OK   0x4000-0x63FF = trozo bajo del bloque    9216 bytes, 0 distintos
    OK   0x8000-0xD2FF = trozo alto (45 bytes que el juego pisa)  21248 bytes
    OK   0xD300-0xD3DF = el cargador (2 bytes de trabajo)    224 bytes
    OK   y los pisados son los que se esperan   45 direcciones

    OK   tabla de nombres, sin la franja del oleaje    704 bytes, 0 distintos
    OK   patrones de las baldosas que se ven    0 distintos
    OK   colores de las baldosas que se ven     0 distintos

    OK   0x4000-0x63FF = trozo bajo del bloque    9216 bytes, 0 distintos
    OK   0x8000-0xD2FF: lo pisado cae en las dos zonas de trabajo 743 bytes
    OK   patrones de la fuente del barco, los tres tercios  6144 bytes, 0 distintos
    OK   la ventana del mapa de 128x52    768 baldosas, 0 distintas

    OK: la maquina dice lo mismo que el desensamblado

### Lo que cada linea demuestra

**El reparto de la cinta sale a cero diferencias** en 0x4000-0x63FF, en las dos
partes. O sea que el troceado del bloque sin cabecera -tres bytes de sincronia,
0x2400 abajo, 0x5300 arriba- es exactamente lo que hace la maquina.

De los 21.248 bytes del trozo alto de la primera parte, la maquina solo pisa
**45**, y son exactamente los que el listado dice que se pisan: 0x915B, una
baldosa que retoca el arranque, y 0x9E05-0x9E53, los sprites que la rutina de
0x4B1E voltea en memoria para dibujar al muneco mirando al otro lado.

En la segunda parte los **743 bytes pisados caen todos** en las dos zonas de
trabajo declaradas: la ficha del barco (0xB000) y la copia de la pantalla
(0xB058-0xB357).

La **pantalla 0 montada a mano** desde la cinta, repitiendo las tres rutinas de
volcado del juego, coincide byte a byte con la VRAM real en todas las baldosas
que se ven. Eso es lo que cierra que las tres rutinas de volcado -y con ellas
los limites de los 103 bloques de datos- estan bien leidas.

Y la **ventana de 32x24 del mapa del barco coincide en las 768 baldosas** con el
recorte del mapa de 128x52 por la columna 50 y la fila 16, que son los dos
primeros bytes de 0xCBC6. Si el ancho de 128 estuviera mal, esto saldria a
cientos de diferencias.

### Las diferencias que aparecen y no son error

Estan enumeradas una a una dentro del propio `coteja.py`, no escondidas:

- **el oleaje de las filas 18 y 19**, que se anima y por tanto no coincide con
  ninguna foto fija;
- **las baldosas 199 en adelante del tercer tercio**, que son la franja de
  texto: se pinta con la fuente de la ROM del BASIC, que no viene en la cinta;
- **los sprites**, que el juego voltea en memoria segun hacia donde mira el
  muneco.

### Como llegar a la segunda parte

La segunda mitad no se alcanza sin jugar la primera entera. Para volcarla,
`omsx_parte2.tcl` fuerza el salto que el propio juego hace al terminar:

    ld hl,(0xD300) / push hl / ret

que es lo que devuelve el control al cargador para que pida el bloque siguiente.

### Lo que esto NO demuestra

Que se haya jugado una partida completa. **No se ha jugado.** Los nombres de las
pantallas salen de mirar los dibujos, y las mecanicas -que hace cada objeto,
como se avanza de pantalla, que cuenta cada contratiempo- salen de leer el
codigo. Una partida de verdad seguramente corregiria alguna. Esta dicho tambien
en [Preguntas abiertas](CURIOSIDADES.html).

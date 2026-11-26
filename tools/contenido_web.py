#!/usr/bin/env python3
"""El CONTENIDO de la portada: los hallazgos y los pies de la galeria.

Va aparte de make_web.py a proposito. make_web.py es el generador -la
plantilla, la maquetacion, el HTML- y no cambia de un juego al siguiente; esto
es lo unico que hay que reescribir entero en cada cinta. Teniendolo separado
no hay que ir buscando los textos del juego anterior dentro del generador, que
es justo como se han colado los nombres equivocados otras veces.

Cada hallazgo es (titulo, html) y cada entrada de galeria
(fichero, pie en castellano, pie en ingles).
"""


GALERIA = [
    ("carga.png",
     "<b>La pantalla de carga</b>, montada desde la tabla de nombres de "
     "0xD000 del fichero <code>CARGA</code>. Es la unica pieza de la cinta que "
     "nombra a la casa, y lo hace con una errata: <b>OMIKRON Softwarwe</b>, en "
     "vertical por el margen derecho",
     "<b>The loading screen</b>, built from the name table at 0xD000 of the "
     "<code>CARGA</code> file. It is the only piece on the tape that names the "
     "publisher, and it does so with a typo: <b>OMIKRON Softwarwe</b>, running "
     "down the right margin"),
    ("p1_fase0.png",
     "<b>Pantalla 0</b>, la calle del puerto de Palos: la taberna con su "
     "rotulo, el ancla, el muelle y el agua. Tabla de nombres en 0x82F5",
     "<b>Screen 0</b>, the street of the port of Palos: the tavern with its "
     "sign, the anchor, the quay and the water. Name table at 0x82F5"),
    ("p1_fase1.png",
     "<b>Pantalla 1</b>: un porton claveteado entre dos casas. Tabla de "
     "nombres en 0x85F5",
     "<b>Screen 1</b>: a studded gate between two houses. Name table at "
     "0x85F5"),
    ("p1_fase2.png",
     "<b>Pantalla 2</b>: un patio con escalera y toneles, con un ave cruzando "
     "por la izquierda. Tabla de nombres en 0x88F5",
     "<b>Screen 2</b>: a courtyard with a staircase and barrels, and a bird "
     "crossing on the left. Name table at 0x88F5"),
    ("p1_fase3.png",
     "<b>Pantalla 3</b>, la iglesia: crucifijo, altar y vidriera. Tabla de "
     "nombres en 0x8BF5",
     "<b>Screen 3</b>, the church: crucifix, altar and stained glass. Name "
     "table at 0x8BF5"),
    ("p1_fase4.png",
     "<b>Pantalla 4</b>, la sala del mapamundi, con el retrato y la mesa. "
     "Tabla de nombres en 0x8EF5",
     "<b>Screen 4</b>, the map room, with the portrait and the table. Name "
     "table at 0x8EF5"),
    ("p1_fase5.png",
     "<b>Pantalla 5</b>, el interior de la taberna: la barra, las banquetas y "
     "un cuadro de un navio. Tabla de nombres en 0x91F5",
     "<b>Screen 5</b>, inside the tavern: the bar, the stools and a painting "
     "of a ship. Name table at 0x91F5"),
    ("p1_fase6.png",
     "<b>Pantalla 6</b>, la cubierta del barco, con las jarcias y los toneles. "
     "Tabla de nombres en 0x94F5",
     "<b>Screen 6</b>, the ship's deck, with the rigging and the barrels. Name "
     "table at 0x94F5"),
    ("p1_fase7.png",
     "<b>Pantalla 7</b>, el almacen del muelle, donde se compra: se leen AGUA, "
     "VINO y COM... Es la unica que <b>no tiene tabla de nombres propia</b>: "
     "se compone recortando 32 columnas de un mapa de 64x24 que vive en 0x97F5",
     "<b>Screen 7</b>, the quayside warehouse, where you buy: AGUA, VINO and "
     "COM... can be read. It is the only one with <b>no name table of its "
     "own</b>: it is cut as 32 columns out of a 64x24 map living at 0x97F5"),
    ("p1_fin.png",
     "<b>El resumen del final de la primera parte</b>, con las siete cifras: "
     "DINERO, COMIDA, AGUA, VINO, MADERA, TELA y MARINERO. Los rotulos son "
     "dibujo, no texto",
     "<b>The summary at the end of the first half</b>, with the seven figures: "
     "money, food, water, wine, timber, cloth and crew. The labels are "
     "artwork, not text"),
    ("p1_fin_marcado.png",
     "La misma pantalla con <b>cada contador de un color</b>. Como los rotulos "
     "son dibujo, cual es cual hay que medirlo: el bucle de 0x5D0C pinta las "
     "catorce cifras en baldosas SEGUIDAS a partir de la 188, y se buscan esas "
     "baldosas en la tabla de nombres de 0xC310. El paso a la segunda mitad "
     "<b>cruza la COMIDA con la MADERA</b>",
     "The same screen with <b>each counter in its own colour</b>. Since the "
     "labels are artwork, which is which has to be measured: the loop at "
     "0x5D0C paints the fourteen digits on CONSECUTIVE tiles from 188 on, and "
     "those tiles are then looked up in the name table at 0xC310. The handover "
     "to the second half <b>crosses food with timber</b>"),
    ("p2_mapa.png",
     "<b>El interior de la carabela entero</b>: 128 x 52 baldosas, 1024 x 416 "
     "pixeles, descomprimido de los 0x1A00 bytes de 0x9000-0xA9FF. Lo que dice "
     "que el ancho es 128 es el paso de 0x80 entre filas del bucle de 0x4285",
     "<b>The whole inside of the caravel</b>: 128 x 52 tiles, 1024 x 416 "
     "pixels, unpacked from the 0x1A00 bytes at 0x9000-0xA9FF. What says the "
     "width is 128 is the 0x80 step between rows in the loop at 0x4285"),
    ("p2_ventana.png",
     "La <b>ventana de 32x24</b> que el juego recorta de ese plano, aqui desde "
     "la columna 50 y la fila 16. Comprobada baldosa a baldosa contra la VRAM "
     "del emulador: 768 baldosas, 0 distintas",
     "The <b>32x24 window</b> the game cuts out of that plan, here from column "
     "50 and row 16. Checked tile by tile against the emulator's VRAM: 768 "
     "tiles, 0 different"),
    ("p2_carta.png",
     "<b>La carta oceanica</b>, con los tres indicadores -DIAS, ESTADO MORAL y "
     "ESTADO FISICO- y la velocidad del viento. La travesia se juega sobre "
     "20x20 casillas de un byte (0xC98C-0xCB1B): 0 es mar abierto, 1 y 2 "
     "corrientes, y de 3 en adelante un contratiempo que se busca en la tabla "
     "de nueve entradas de 0xC968",
     "<b>The ocean chart</b>, with its three gauges -days, morale and physical "
     "state- and the wind speed. The crossing is played on 20x20 one-byte "
     "squares (0xC98C-0xCB1B): 0 is open sea, 1 and 2 are currents, and 3 "
     "upwards is a setback looked up in the nine-entry table at 0xC968"),
    ("p2_carga.png",
     "<b>Las baldosas de la carga</b>, sacadas de la cinta y puestas en fila: "
     "toneles de duelas para el agua y el vino (0xBF-0xC4), sacos atados para "
     "la comida (0xB9-0xBE), tablones apilados (0xC6-0xC8) y rollos de tela "
     "(0xC5, 0xC9 y 0xCA). Con ellas la rutina de 0x4F60 estiba en la bodega "
     "lo que se compro",
     "<b>The cargo tiles</b>, lifted from the tape and laid out in a row: "
     "staved barrels for water and wine (0xBF-0xC4), tied sacks for food "
     "(0xB9-0xBE), stacked planks (0xC6-0xC8) and rolls of cloth (0xC5, 0xC9 "
     "and 0xCA). With these the routine at 0x4F60 stows the purchase in the "
     "hold"),
    ("p2_final.png",
     "<b>FINAL DE LA TRAVESIA</b>: la costa avistada, con el rotulo en un "
     "recuadro sobre el cielo",
     "<b>FINAL DE LA TRAVESIA</b> -end of the crossing-: land sighted, with "
     "the caption boxed over the sky"),
]

NOMBRE = 'El Descubrimiento de America'

ANIO = 1987

REPOSITORIO = 'https://github.com/antxiko/Descubrimiento-disassembly'
CINTA = 66016
CODIGO = 15504
DATOS = 50512
DENSIDAD = '26,7'
DENSIDAD_EN = '26.7'
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
LISTADOS = 5
RUTINAS = 733
SIN_LEER = 7564
ZONAS = 103

EDITOR = 'Gema/OMK'

PORTADA = {
    'es': dict(
        titulo='El Descubrimiento de America - desensamblado comentado',
        claim='Dos programas que ocupan LAS MISMAS direcciones en momentos distintos, y por eso son cinco listados y no uno; una segunda parte que transcurre dentro de un plano de la carabela de 128x52 baldosas; y 7.564 bytes que no lee nadie, porque la cinta graba bloques de tamano fijo pase lo que pase.',
        ficha=['Gema Software / OMK Software - <b>(c) 1987</b>', 'Cinta, <b>66.371 bytes</b>', 'MSX1 - <b>64 KB de RAM</b>', 'Volcado <b>ac7b7800...</b>'],
        h_num='La cinta en cifras',
        cifras=[('100 %', 'de la cinta explicado'), ('733', 'rutinas con nombre'), ('26,7 %', 'de los listados comentado'), ('15.504', 'bytes de codigo'), ('50.512', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores y de Gema / OMK Software, y la imagen de la cinta no se distribuye.',
        aviso='<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la cinta</b>, ejecutando en Python las mismas rutinas de volcado que corre el Z80. Los listados y las cifras se reproducen con <code>make</code>, y el reensamblado devuelve la cinta entera <b>byte a byte</b>.',
    ),
    'en': dict(
        titulo='El Descubrimiento de America - a commented disassembly',
        claim='Two programs that occupy THE SAME addresses at different times, which is why there are five listings and not one; a second half that plays out inside a 128x52 tile cutaway of the caravel; and 7,564 bytes nobody ever reads, because the tape records fixed-size blocks no matter what.',
        ficha=['Gema Software / OMK Software - <b>(c) 1987</b>', 'Tape, <b>66,371 bytes</b>', 'MSX1 - <b>64 KB of RAM</b>', 'Dump <b>ac7b7800...</b>'],
        h_num='The tape in numbers',
        cifras=[('100%', 'of the tape explained'), ('733', 'named routines'), ('26.7%', 'of the listings commented'), ('15,504', 'bytes of code'), ('50,512', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors and to Gema / OMK Software, and the tape image is not distributed.',
        aviso='<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the tape</b>, by running in Python the same upload routines the Z80 runs. The listings and the numbers are reproducible with <code>make</code>, and reassembling gives back the whole tape <b>byte for byte</b>.',
    ),
}

# La portada: las cifras y el pie tal como estaban
for _i, _c in {'es': ([('100 %', 'de la cinta explicado'), ('733', 'rutinas con nombre'), ('26,7 %', 'de los listados comentado'), ('15.504', 'bytes de codigo'), ('50.512', 'bytes de datos'), ('0', 'bytes sin identificar')], 'La cinta en cifras', 'Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores y de Gema / OMK Software, y la imagen de la cinta no se distribuye.'), 'en': ([('100%', 'of the tape explained'), ('733', 'named routines'), ('26.7%', 'of the listings commented'), ('15,504', 'bytes of code'), ('50,512', 'bytes of data'), ('0', 'bytes unidentified')], 'The tape in numbers', 'This is documentation and preservation work: the code and artwork still belong to their authors and to Gema / OMK Software, and the tape image is not distributed.')}.items():
    PORTADA[_i]["cifras"] = _c[0]
    PORTADA[_i]["h_num"] = _c[1]
    PORTADA[_i]["pie_leg"] = _c[2]
PORTADA['es']['aviso'] = '<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la cinta</b>, ejecutando en Python las mismas rutinas de volcado que corre el Z80. Los listados y las cifras se reproducen con <code>make</code>, y el reensamblado devuelve la cinta entera <b>byte a byte</b>.'
PORTADA['en']['aviso'] = '<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the tape</b>, by running in Python the same upload routines the Z80 runs. The listings and the numbers are reproducible with <code>make</code>, and reassembling gives back the whole tape <b>byte for byte</b>.'

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the tape draws', 'Lo que dibuja la cinta',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'rotulo.png'

PIE_LEGAL = {'es': '<em>El Descubrimiento de America</em> lo publico Gema Software / OMK Software para MSX en 1987, en cinta. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion, y la imagen de la cinta no se distribuye.', 'en': '<em>El Descubrimiento de America</em> was published by Gema Software / OMK Software for the MSX in 1987, on tape. All rights in the game remain with their holders. This is preservation, study and documentation work, and the tape image is not distributed.'}

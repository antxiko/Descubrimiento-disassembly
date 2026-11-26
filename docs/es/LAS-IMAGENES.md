# Lo que dibuja la cinta

Debajo de cada imagen esta de donde sale y que se esta viendo.

![La pantalla de carga, montada desde la tabla de nombres de 0xD000 del fichero CARGA. Es la unica pieza de la cinta que nombra a la casa, y lo hace con una errata: OMIKRON Softwarwe, en vertical por el margen derecho](../imagenes/carga.png)

*<b>La pantalla de carga</b>, montada desde la tabla de nombres de 0xD000 del fichero <code>CARGA</code>. Es la unica pieza de la cinta que nombra a la casa, y lo hace con una errata: <b>OMIKRON Softwarwe</b>, en vertical por el margen derecho*

![Pantalla 0, la calle del puerto de Palos: la taberna con su rotulo, el ancla, el muelle y el agua. Tabla de nombres en 0x82F5](../imagenes/p1_fase0.png)

*<b>Pantalla 0</b>, la calle del puerto de Palos: la taberna con su rotulo, el ancla, el muelle y el agua. Tabla de nombres en 0x82F5*

![Pantalla 1: un porton claveteado entre dos casas. Tabla de nombres en 0x85F5](../imagenes/p1_fase1.png)

*<b>Pantalla 1</b>: un porton claveteado entre dos casas. Tabla de nombres en 0x85F5*

![Pantalla 2: un patio con escalera y toneles, con un ave cruzando por la izquierda. Tabla de nombres en 0x88F5](../imagenes/p1_fase2.png)

*<b>Pantalla 2</b>: un patio con escalera y toneles, con un ave cruzando por la izquierda. Tabla de nombres en 0x88F5*

![Pantalla 3, la iglesia: crucifijo, altar y vidriera. Tabla de nombres en 0x8BF5](../imagenes/p1_fase3.png)

*<b>Pantalla 3</b>, la iglesia: crucifijo, altar y vidriera. Tabla de nombres en 0x8BF5*

![Pantalla 4, la sala del mapamundi, con el retrato y la mesa. Tabla de nombres en 0x8EF5](../imagenes/p1_fase4.png)

*<b>Pantalla 4</b>, la sala del mapamundi, con el retrato y la mesa. Tabla de nombres en 0x8EF5*

![Pantalla 5, el interior de la taberna: la barra, las banquetas y un cuadro de un navio. Tabla de nombres en 0x91F5](../imagenes/p1_fase5.png)

*<b>Pantalla 5</b>, el interior de la taberna: la barra, las banquetas y un cuadro de un navio. Tabla de nombres en 0x91F5*

![Pantalla 6, la cubierta del barco, con las jarcias y los toneles. Tabla de nombres en 0x94F5](../imagenes/p1_fase6.png)

*<b>Pantalla 6</b>, la cubierta del barco, con las jarcias y los toneles. Tabla de nombres en 0x94F5*

![Pantalla 7, el almacen del muelle, donde se compra: se leen AGUA, VINO y COM... Es la unica que no tiene tabla de nombres propia: se compone recortando 32 columnas de un mapa de 64x24 que vive en 0x97F5](../imagenes/p1_fase7.png)

*<b>Pantalla 7</b>, el almacen del muelle, donde se compra: se leen AGUA, VINO y COM... Es la unica que <b>no tiene tabla de nombres propia</b>: se compone recortando 32 columnas de un mapa de 64x24 que vive en 0x97F5*

![El resumen del final de la primera parte, con las siete cifras: DINERO, COMIDA, AGUA, VINO, MADERA, TELA y MARINERO. Los rotulos son dibujo, no texto](../imagenes/p1_fin.png)

*<b>El resumen del final de la primera parte</b>, con las siete cifras: DINERO, COMIDA, AGUA, VINO, MADERA, TELA y MARINERO. Los rotulos son dibujo, no texto*

![La misma pantalla con cada contador de un color. Como los rotulos son dibujo, cual es cual hay que medirlo: el bucle de 0x5D0C pinta las catorce cifras en baldosas SEGUIDAS a partir de la 188, y se buscan esas baldosas en la tabla de nombres de 0xC310. El paso a la segunda mitad cruza la COMIDA con la MADERA](../imagenes/p1_fin_marcado.png)

*La misma pantalla con <b>cada contador de un color</b>. Como los rotulos son dibujo, cual es cual hay que medirlo: el bucle de 0x5D0C pinta las catorce cifras en baldosas SEGUIDAS a partir de la 188, y se buscan esas baldosas en la tabla de nombres de 0xC310. El paso a la segunda mitad <b>cruza la COMIDA con la MADERA</b>*

![El interior de la carabela entero: 128 x 52 baldosas, 1024 x 416 pixeles, descomprimido de los 0x1A00 bytes de 0x9000-0xA9FF. Lo que dice que el ancho es 128 es el paso de 0x80 entre filas del bucle de 0x4285](../imagenes/p2_mapa.png)

*<b>El interior de la carabela entero</b>: 128 x 52 baldosas, 1024 x 416 pixeles, descomprimido de los 0x1A00 bytes de 0x9000-0xA9FF. Lo que dice que el ancho es 128 es el paso de 0x80 entre filas del bucle de 0x4285*

![La ventana de 32x24 que el juego recorta de ese plano, aqui desde la columna 50 y la fila 16. Comprobada baldosa a baldosa contra la VRAM del emulador: 768 baldosas, 0 distintas](../imagenes/p2_ventana.png)

*La <b>ventana de 32x24</b> que el juego recorta de ese plano, aqui desde la columna 50 y la fila 16. Comprobada baldosa a baldosa contra la VRAM del emulador: 768 baldosas, 0 distintas*

![La carta oceanica, con los tres indicadores -DIAS, ESTADO MORAL y ESTADO FISICO- y la velocidad del viento. La travesia se juega sobre 20x20 casillas de un byte (0xC98C-0xCB1B): 0 es mar abierto, 1 y 2 corrientes, y de 3 en adelante un contratiempo que se busca en la tabla de nueve entradas de 0xC968](../imagenes/p2_carta.png)

*<b>La carta oceanica</b>, con los tres indicadores -DIAS, ESTADO MORAL y ESTADO FISICO- y la velocidad del viento. La travesia se juega sobre 20x20 casillas de un byte (0xC98C-0xCB1B): 0 es mar abierto, 1 y 2 corrientes, y de 3 en adelante un contratiempo que se busca en la tabla de nueve entradas de 0xC968*

![Las baldosas de la carga, sacadas de la cinta y puestas en fila: toneles de duelas para el agua y el vino (0xBF-0xC4), sacos atados para la comida (0xB9-0xBE), tablones apilados (0xC6-0xC8) y rollos de tela (0xC5, 0xC9 y 0xCA). Con ellas la rutina de 0x4F60 estiba en la bodega lo que se compro](../imagenes/p2_carga.png)

*<b>Las baldosas de la carga</b>, sacadas de la cinta y puestas en fila: toneles de duelas para el agua y el vino (0xBF-0xC4), sacos atados para la comida (0xB9-0xBE), tablones apilados (0xC6-0xC8) y rollos de tela (0xC5, 0xC9 y 0xCA). Con ellas la rutina de 0x4F60 estiba en la bodega lo que se compro*

![FINAL DE LA TRAVESIA: la costa avistada, con el rotulo en un recuadro sobre el cielo](../imagenes/p2_final.png)

*<b>FINAL DE LA TRAVESIA</b>: la costa avistada, con el rotulo en un recuadro sobre el cielo*

# What the tape draws

Under each picture is where it comes from and what is on it.

![The loading screen, built from the name table at 0xD000 of the CARGA file. It is the only piece on the tape that names the publisher, and it does so with a typo: OMIKRON Softwarwe, running down the right margin](imagenes/carga.png)

*<b>The loading screen</b>, built from the name table at 0xD000 of the <code>CARGA</code> file. It is the only piece on the tape that names the publisher, and it does so with a typo: <b>OMIKRON Softwarwe</b>, running down the right margin*

![Screen 0, the street of the port of Palos: the tavern with its sign, the anchor, the quay and the water. Name table at 0x82F5](imagenes/p1_fase0.png)

*<b>Screen 0</b>, the street of the port of Palos: the tavern with its sign, the anchor, the quay and the water. Name table at 0x82F5*

![Screen 1: a studded gate between two houses. Name table at 0x85F5](imagenes/p1_fase1.png)

*<b>Screen 1</b>: a studded gate between two houses. Name table at 0x85F5*

![Screen 2: a courtyard with a staircase and barrels, and a bird crossing on the left. Name table at 0x88F5](imagenes/p1_fase2.png)

*<b>Screen 2</b>: a courtyard with a staircase and barrels, and a bird crossing on the left. Name table at 0x88F5*

![Screen 3, the church: crucifix, altar and stained glass. Name table at 0x8BF5](imagenes/p1_fase3.png)

*<b>Screen 3</b>, the church: crucifix, altar and stained glass. Name table at 0x8BF5*

![Screen 4, the map room, with the portrait and the table. Name table at 0x8EF5](imagenes/p1_fase4.png)

*<b>Screen 4</b>, the map room, with the portrait and the table. Name table at 0x8EF5*

![Screen 5, inside the tavern: the bar, the stools and a painting of a ship. Name table at 0x91F5](imagenes/p1_fase5.png)

*<b>Screen 5</b>, inside the tavern: the bar, the stools and a painting of a ship. Name table at 0x91F5*

![Screen 6, the ship's deck, with the rigging and the barrels. Name table at 0x94F5](imagenes/p1_fase6.png)

*<b>Screen 6</b>, the ship's deck, with the rigging and the barrels. Name table at 0x94F5*

![Screen 7, the quayside warehouse, where you buy: AGUA, VINO and COM... can be read. It is the only one with no name table of its own: it is cut as 32 columns out of a 64x24 map living at 0x97F5](imagenes/p1_fase7.png)

*<b>Screen 7</b>, the quayside warehouse, where you buy: AGUA, VINO and COM... can be read. It is the only one with <b>no name table of its own</b>: it is cut as 32 columns out of a 64x24 map living at 0x97F5*

![The summary at the end of the first half, with the seven figures: money, food, water, wine, timber, cloth and crew. The labels are artwork, not text](imagenes/p1_fin.png)

*<b>The summary at the end of the first half</b>, with the seven figures: money, food, water, wine, timber, cloth and crew. The labels are artwork, not text*

![The same screen with each counter in its own colour. Since the labels are artwork, which is which has to be measured: the loop at 0x5D0C paints the fourteen digits on CONSECUTIVE tiles from 188 on, and those tiles are then looked up in the name table at 0xC310. The handover to the second half crosses food with timber](imagenes/p1_fin_marcado.png)

*The same screen with <b>each counter in its own colour</b>. Since the labels are artwork, which is which has to be measured: the loop at 0x5D0C paints the fourteen digits on CONSECUTIVE tiles from 188 on, and those tiles are then looked up in the name table at 0xC310. The handover to the second half <b>crosses food with timber</b>*

![The whole inside of the caravel: 128 x 52 tiles, 1024 x 416 pixels, unpacked from the 0x1A00 bytes at 0x9000-0xA9FF. What says the width is 128 is the 0x80 step between rows in the loop at 0x4285](imagenes/p2_mapa.png)

*<b>The whole inside of the caravel</b>: 128 x 52 tiles, 1024 x 416 pixels, unpacked from the 0x1A00 bytes at 0x9000-0xA9FF. What says the width is 128 is the 0x80 step between rows in the loop at 0x4285*

![The 32x24 window the game cuts out of that plan, here from column 50 and row 16. Checked tile by tile against the emulator's VRAM: 768 tiles, 0 different](imagenes/p2_ventana.png)

*The <b>32x24 window</b> the game cuts out of that plan, here from column 50 and row 16. Checked tile by tile against the emulator's VRAM: 768 tiles, 0 different*

![The ocean chart, with its three gauges -days, morale and physical state- and the wind speed. The crossing is played on 20x20 one-byte squares (0xC98C-0xCB1B): 0 is open sea, 1 and 2 are currents, and 3 upwards is a setback looked up in the nine-entry table at 0xC968](imagenes/p2_carta.png)

*<b>The ocean chart</b>, with its three gauges -days, morale and physical state- and the wind speed. The crossing is played on 20x20 one-byte squares (0xC98C-0xCB1B): 0 is open sea, 1 and 2 are currents, and 3 upwards is a setback looked up in the nine-entry table at 0xC968*

![The cargo tiles, lifted from the tape and laid out in a row: staved barrels for water and wine (0xBF-0xC4), tied sacks for food (0xB9-0xBE), stacked planks (0xC6-0xC8) and rolls of cloth (0xC5, 0xC9 and 0xCA). With these the routine at 0x4F60 stows the purchase in the hold](imagenes/p2_carga.png)

*<b>The cargo tiles</b>, lifted from the tape and laid out in a row: staved barrels for water and wine (0xBF-0xC4), tied sacks for food (0xB9-0xBE), stacked planks (0xC6-0xC8) and rolls of cloth (0xC5, 0xC9 and 0xCA). With these the routine at 0x4F60 stows the purchase in the hold*

![FINAL DE LA TRAVESIA -end of the crossing-: land sighted, with the caption boxed over the sky](imagenes/p2_final.png)

*<b>FINAL DE LA TRAVESIA</b> -end of the crossing-: land sighted, with the caption boxed over the sky*

/* ═══════════════════════════
   precio_cba_cache.js  -  Grupo Elyon
   Generado por update_precio_cba_cache.py el 20/12/2026 11:04
   Precio de OFERTA de departamentos en venta en Cordoba capital,
   en dolares por m2. Es precio PEDIDO, no escriturado.
   Roomix: serie mensual propia (CSV) + valor de departamentos.
   Mudafy: monitor diario, sirve de control cruzado.
   NO editar a mano: se pisa en cada corrida.
═══════════════════════════ */
window.PRECIO_CBA_CACHE = {
  chequeado: "2026-12-20T11:04:27",
  aviso: null,
  updated: "2026-12-20T11:04:27",
  source: "Roomix + Mudafy · precio de oferta",
  roomix: {
    nombre: "Roomix",
    mes: "2026-11",
    mesSerie: "2026-11",
    deptosUsdM2: 1633,
    deptosAvisos: 5287,
    totalUsdM2: 1306,
    varIa: null,
    url: "https://roomix.ai/roomix-index/cordoba-capital",
    serie: [["2025-08",1071],["2025-09",1076],["2025-10",1206],["2025-11",1233],["2025-12",1217],["2026-01",1218],["2026-02",1224],["2026-03",1230],["2026-04",1230],["2026-05",1256],["2026-06",1238],["2026-07",1250],["2026-08",1277],["2026-09",1291],["2026-10",1309],["2026-11",1306]],
    serieDeptos: [["2026-11",1633]],
    barrios: [["Valle Escondido",2500],["Villa Belgrano",2037],["Nueva Córdoba",1954],["General Paz",1745],["Güemes",1393],["Cofico",1341],["Argüello",1285],["El Viejo Algarrobo",1278],["Manantiales",1240],["Centro",1222],["Alto Alberdi",1200],["Alberdi",1146],["Altos de General Paz",1134],["Observatorio",1129],["Alta Córdoba",1091],["Nobu Town",972],["General Pueyrredón",921],["San Martín",894],["Paso de los Andes",890],["Docta",872],["Juniors",828],["Siete Soles Naturaleza Urbana",797],["Las Palmas",778],["San Salvador",696]]
  },
  mudafy: {
    nombre: "Mudafy",
    mes: "2026-12",
    fecha: "20/12/2026",
    deptosUsdM2: 1526,
    tipico: 107000,
    url: "https://mudafy.com.ar/monitor-inmobiliario/cordoba-cordoba-capital",
    serieDeptos: [["2026-12",1526]]
  }
};

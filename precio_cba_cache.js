/* ═══════════════════════════
   precio_cba_cache.js  -  Grupo Elyon
   Generado por update_precio_cba_cache.py el 26/12/2026 11:04
   Precio de OFERTA de departamentos en venta en Cordoba capital,
   en dolares por m2. Es precio PEDIDO, no escriturado.
   Roomix: serie mensual propia (CSV) + valor de departamentos.
   Mudafy: monitor diario, sirve de control cruzado.
   NO editar a mano: se pisa en cada corrida.
═══════════════════════════ */
window.PRECIO_CBA_CACHE = {
  chequeado: "2026-12-26T11:04:33",
  aviso: null,
  updated: "2026-12-26T11:04:33",
  source: "Roomix + Mudafy · precio de oferta",
  roomix: {
    nombre: "Roomix",
    mes: "2026-12",
    mesSerie: "2026-11",
    deptosUsdM2: 1636,
    deptosAvisos: 4654,
    totalUsdM2: 1306,
    varIa: null,
    url: "https://roomix.ai/roomix-index/cordoba-capital",
    serie: [["2025-08",1071],["2025-09",1076],["2025-10",1206],["2025-11",1233],["2025-12",1217],["2026-01",1218],["2026-02",1224],["2026-03",1230],["2026-04",1230],["2026-05",1256],["2026-06",1238],["2026-07",1250],["2026-08",1277],["2026-09",1291],["2026-10",1309],["2026-11",1306]],
    serieDeptos: [["2026-11",1633],["2026-12",1636]],
    barrios: [["Valle Escondido",2320],["Villa Belgrano",2067],["Nueva Córdoba",1947],["General Paz",1750],["Güemes",1400],["Cofico",1354],["El Viejo Algarrobo",1278],["Argüello",1273],["Manantiales",1240],["Centro",1229],["Alto Alberdi",1186],["Observatorio",1182],["Alberdi",1169],["Alta Córdoba",1101],["San Martín",906],["Nobu Town",903],["Docta",861],["Paso de los Andes",849],["General Pueyrredón",787],["Juniors",784],["Siete Soles Naturaleza Urbana",768],["Las Palmas",761],["San Salvador",726],["Villa Warcalde",682]]
  },
  mudafy: {
    nombre: "Mudafy",
    mes: "2026-12",
    fecha: "26/12/2026",
    deptosUsdM2: 1537,
    tipico: 107000,
    url: "https://mudafy.com.ar/monitor-inmobiliario/cordoba-cordoba-capital",
    serieDeptos: [["2026-12",1537]]
  }
};

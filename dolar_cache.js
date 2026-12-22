/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-22T13:03:50
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1690.0, venta: 1710.0, fecha: "2026-12-22" },
  ccl: { compra: 1759.4, venta: 1760.1, fecha: "2026-12-22" },
  cripto: { compra: 1753.64, venta: 1758.14, fecha: "2026-12-22" },
  euroBlue: { compra: 1798.0, venta: 1819.0, fecha: "2026-12-22", ventaAnt: 1814.0, fechaAnt: "2026-12-21", varDia: 0.28 },
  euroOficial: { compra: 1707.0, venta: 1761.0, fecha: "2026-12-22", ventaAnt: 1761.0, fechaAnt: "2026-12-21", varDia: 0.0 },
  mayorista: { compra: 1619.0, venta: 1628.0, fecha: "2026-12-22" },
  mep: { compra: 1665.1, venta: 1667.0, fecha: "2026-12-22" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-22" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-22T13:03:50"
};

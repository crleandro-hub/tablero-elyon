/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-26T11:03:59
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1685.0, venta: 1705.0, fecha: "2026-12-26" },
  ccl: { compra: 1748.8, venta: 1751.3, fecha: "2026-12-26" },
  cripto: { compra: 1744.32, venta: 1749.86, fecha: "2026-12-26" },
  euroBlue: { compra: 1812.0, venta: 1833.0, fecha: "2026-12-25", ventaAnt: 1814.0, fechaAnt: "2026-12-23", varDia: 1.05 },
  euroOficial: { compra: 1726.0, venta: 1780.0, fecha: "2026-12-25", ventaAnt: 1761.0, fechaAnt: "2026-12-23", varDia: 1.08 },
  mayorista: { compra: 1620.0, venta: 1629.0, fecha: "2026-12-23" },
  mep: { compra: 1597.0, venta: 1928.8, fecha: "2026-12-26" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-24" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-26T11:03:59"
};

/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-28T13:03:49
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1700.0, venta: 1720.0, fecha: "2026-12-28" },
  ccl: { compra: 1755.1, venta: 1755.6, fecha: "2026-12-28" },
  cripto: { compra: 1757.08, venta: 1763.04, fecha: "2026-12-28" },
  euroBlue: { compra: 1828.0, venta: 1849.0, fecha: "2026-12-28", ventaAnt: 1833.0, fechaAnt: "2026-12-25", varDia: 0.87 },
  euroOficial: { compra: 1726.0, venta: 1780.0, fecha: "2026-12-28", ventaAnt: 1780.0, fechaAnt: "2026-12-25", varDia: 0.0 },
  mayorista: { compra: 1621.0, venta: 1630.0, fecha: "2026-12-28" },
  mep: { compra: 1658.5, venta: 1662.1, fecha: "2026-12-28" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-28" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-28T13:03:49"
};

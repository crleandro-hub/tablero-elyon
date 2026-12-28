/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-28T12:03:49
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1685.0, venta: 1705.0, fecha: "2026-12-28" },
  ccl: { compra: 1756.6, venta: 1757.5, fecha: "2026-12-28" },
  cripto: { compra: 1757.99, venta: 1764.85, fecha: "2026-12-28" },
  euroBlue: { compra: 1828.0, venta: 1849.0, fecha: "2026-12-28", ventaAnt: 1833.0, fechaAnt: "2026-12-25", varDia: 0.87 },
  euroOficial: { compra: 1726.0, venta: 1780.0, fecha: "2026-12-28", ventaAnt: 1780.0, fechaAnt: "2026-12-25", varDia: 0.0 },
  mayorista: { compra: 1621.0, venta: 1630.0, fecha: "2026-12-28" },
  mep: { compra: 1661.5, venta: 1664.4, fecha: "2026-12-28" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-28" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-28T12:03:49"
};

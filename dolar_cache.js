/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-09T15:03:52
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1650.0, venta: 1670.0, fecha: "2026-12-09" },
  ccl: { compra: 1751.0, venta: 1751.3, fecha: "2026-12-09" },
  cripto: { compra: 1745.76, venta: 1749.58, fecha: "2026-12-09" },
  euroBlue: { compra: 1793.0, venta: 1815.0, fecha: "2026-12-09", ventaAnt: 1804.0, fechaAnt: "2026-12-08", varDia: 0.61 },
  euroOficial: { compra: 1739.0, venta: 1793.0, fecha: "2026-12-09", ventaAnt: 1788.0, fechaAnt: "2026-12-08", varDia: 0.28 },
  mayorista: { compra: 1615.0, venta: 1624.0, fecha: "2026-12-09" },
  mep: { compra: 1657.5, venta: 1659.0, fecha: "2026-12-09" },
  oficial: { compra: 1600.0, venta: 1650.0, fecha: "2026-12-09" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-09T15:03:52"
};

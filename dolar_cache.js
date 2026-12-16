/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-16T15:03:52
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1675.0, venta: 1695.0, fecha: "2026-12-16" },
  ccl: { compra: 1753.4, venta: 1754.1, fecha: "2026-12-16" },
  cripto: { compra: 1748.11, venta: 1755.4, fecha: "2026-12-16" },
  euroBlue: { compra: 1801.0, venta: 1823.0, fecha: "2026-12-16", ventaAnt: 1833.0, fechaAnt: "2026-12-15", varDia: -0.55 },
  euroOficial: { compra: 1715.0, venta: 1769.0, fecha: "2026-12-16", ventaAnt: 1774.0, fechaAnt: "2026-12-15", varDia: -0.28 },
  mayorista: { compra: 1612.0, venta: 1621.0, fecha: "2026-12-16" },
  mep: { compra: 1656.8, venta: 1658.4, fecha: "2026-12-16" },
  oficial: { compra: 1600.0, venta: 1650.0, fecha: "2026-12-16" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-16T15:03:52"
};

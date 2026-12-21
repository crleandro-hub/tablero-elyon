/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-21T10:04:05
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1670.0, venta: 1690.0, fecha: "2026-12-21" },
  ccl: { compra: 1746.3, venta: 1748.2, fecha: "2026-12-21" },
  cripto: { compra: 1745.55, venta: 1749.48, fecha: "2026-12-21" },
  euroBlue: { compra: 1777.0, venta: 1798.0, fecha: "2026-12-21", ventaAnt: 1798.0, fechaAnt: "2026-12-18", varDia: 0.0 },
  euroOficial: { compra: 1702.0, venta: 1755.0, fecha: "2026-12-21", ventaAnt: 1755.0, fechaAnt: "2026-12-18", varDia: 0.0 },
  mayorista: { compra: 1616.0, venta: 1625.0, fecha: "2026-12-18" },
  mep: { compra: 1655.5, venta: 1661.3, fecha: "2026-12-21" },
  oficial: { compra: 1600.0, venta: 1650.0, fecha: "2026-12-18" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-21T10:04:05"
};

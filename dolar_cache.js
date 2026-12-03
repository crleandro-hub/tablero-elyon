/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-03T11:04:03
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1655.0, venta: 1675.0, fecha: "2026-12-03" },
  ccl: { compra: 1746.4, venta: 1746.4, fecha: "2026-12-03" },
  cripto: { compra: 1741.86, venta: 1745.91, fecha: "2026-12-03" },
  euroBlue: { compra: 1799.0, venta: 1821.0, fecha: "2026-12-03", ventaAnt: 1815.0, fechaAnt: "2026-12-02", varDia: 0.33 },
  euroOficial: { compra: 1728.0, venta: 1783.0, fecha: "2026-12-03", ventaAnt: 1783.0, fechaAnt: "2026-12-02", varDia: 0.0 },
  mayorista: { compra: 1610.0, venta: 1619.0, fecha: "2026-12-03" },
  mep: { compra: 1656.4, venta: 1656.4, fecha: "2026-12-03" },
  oficial: { compra: 1590.0, venta: 1640.0, fecha: "2026-12-03" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-03T11:04:03"
};

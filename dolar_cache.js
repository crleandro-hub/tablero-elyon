/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-03T13:03:54
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1655.0, venta: 1675.0, fecha: "2026-12-03" },
  ccl: { compra: 1750.2, venta: 1750.5, fecha: "2026-12-03" },
  cripto: { compra: 1744.82, venta: 1753.85, fecha: "2026-12-03" },
  euroBlue: { compra: 1799.0, venta: 1821.0, fecha: "2026-12-03", ventaAnt: 1815.0, fechaAnt: "2026-12-02", varDia: 0.33 },
  euroOficial: { compra: 1734.0, venta: 1788.0, fecha: "2026-12-03", ventaAnt: 1783.0, fechaAnt: "2026-12-02", varDia: 0.28 },
  mayorista: { compra: 1610.0, venta: 1619.0, fecha: "2026-12-03" },
  mep: { compra: 1659.3, venta: 1661.0, fecha: "2026-12-03" },
  oficial: { compra: 1595.0, venta: 1645.0, fecha: "2026-12-03" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-03T13:03:54"
};

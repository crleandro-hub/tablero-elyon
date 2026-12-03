/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-03T17:04:40
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1645.0, venta: 1665.0, fecha: "2026-12-03" },
  ccl: { compra: 1750.1, venta: 1750.7, fecha: "2026-12-03" },
  cripto: { compra: 1744.87, venta: 1748.75, fecha: "2026-12-03" },
  euroBlue: { compra: 1788.0, venta: 1810.0, fecha: "2026-12-03", ventaAnt: 1815.0, fechaAnt: "2026-12-02", varDia: -0.28 },
  euroOficial: { compra: 1734.0, venta: 1788.0, fecha: "2026-12-03", ventaAnt: 1783.0, fechaAnt: "2026-12-02", varDia: 0.28 },
  mayorista: { compra: 1609.0, venta: 1618.0, fecha: "2026-12-03" },
  mep: { compra: 1653.6, venta: 1656.7, fecha: "2026-12-03" },
  oficial: { compra: 1595.0, venta: 1645.0, fecha: "2026-12-03" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-03T17:04:40"
};

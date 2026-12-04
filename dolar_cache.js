/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-04T15:03:49
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1640.0, venta: 1660.0, fecha: "2026-12-04" },
  ccl: { compra: 1747.7, venta: 1748.6, fecha: "2026-12-04" },
  cripto: { compra: 1742.88, venta: 1747.0, fecha: "2026-12-04" },
  euroBlue: { compra: 1783.0, venta: 1804.0, fecha: "2026-12-04", ventaAnt: 1810.0, fechaAnt: "2026-12-03", varDia: -0.33 },
  euroOficial: { compra: 1734.0, venta: 1788.0, fecha: "2026-12-04", ventaAnt: 1788.0, fechaAnt: "2026-12-03", varDia: 0.0 },
  mayorista: { compra: 1610.0, venta: 1619.0, fecha: "2026-12-04" },
  mep: { compra: 1654.4, venta: 1656.5, fecha: "2026-12-04" },
  oficial: { compra: 1595.0, venta: 1645.0, fecha: "2026-12-04" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-04T15:03:49"
};

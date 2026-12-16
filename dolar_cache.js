/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-16T17:03:51
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1680.0, venta: 1700.0, fecha: "2026-12-16" },
  ccl: { compra: 1750.5, venta: 1751.1, fecha: "2026-12-16" },
  cripto: { compra: 1746.12, venta: 1749.94, fecha: "2026-12-16" },
  euroBlue: { compra: 1806.0, venta: 1828.0, fecha: "2026-12-16", ventaAnt: 1833.0, fechaAnt: "2026-12-15", varDia: -0.27 },
  euroOficial: { compra: 1715.0, venta: 1769.0, fecha: "2026-12-16", ventaAnt: 1774.0, fechaAnt: "2026-12-15", varDia: -0.28 },
  mayorista: { compra: 1609.0, venta: 1618.0, fecha: "2026-12-16" },
  mep: { compra: 1653.1, venta: 1655.1, fecha: "2026-12-16" },
  oficial: { compra: 1595.0, venta: 1645.0, fecha: "2026-12-16" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-16T17:03:51"
};

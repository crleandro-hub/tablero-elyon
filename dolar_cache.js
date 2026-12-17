/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-17T16:03:53
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1680.0, venta: 1700.0, fecha: "2026-12-17" },
  ccl: { compra: 1741.4, venta: 1741.9, fecha: "2026-12-17" },
  cripto: { compra: 1737.89, venta: 1741.82, fecha: "2026-12-17" },
  euroBlue: { compra: 1801.0, venta: 1823.0, fecha: "2026-12-17", ventaAnt: 1828.0, fechaAnt: "2026-12-16", varDia: -0.27 },
  euroOficial: { compra: 1715.0, venta: 1769.0, fecha: "2026-12-17", ventaAnt: 1769.0, fechaAnt: "2026-12-16", varDia: 0.0 },
  mayorista: { compra: 1610.0, venta: 1619.0, fecha: "2026-12-17" },
  mep: { compra: 1646.7, venta: 1649.7, fecha: "2026-12-17" },
  oficial: { compra: 1595.0, venta: 1645.0, fecha: "2026-12-17" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-17T16:03:53"
};

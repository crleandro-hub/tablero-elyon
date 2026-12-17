/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-17T11:03:50
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1680.0, venta: 1700.0, fecha: "2026-12-17" },
  ccl: { compra: 1743.8, venta: 1746.3, fecha: "2026-12-17" },
  cripto: { compra: 1743.39, venta: 1747.42, fecha: "2026-12-17" },
  euroBlue: { compra: 1804.0, venta: 1825.0, fecha: "2026-12-17", ventaAnt: 1828.0, fechaAnt: "2026-12-16", varDia: -0.16 },
  euroOficial: { compra: 1715.0, venta: 1769.0, fecha: "2026-12-17", ventaAnt: 1769.0, fechaAnt: "2026-12-16", varDia: 0.0 },
  mayorista: { compra: 1609.0, venta: 1618.0, fecha: "2026-12-16" },
  mep: { compra: 1648.5, venta: 1653.6, fecha: "2026-12-17" },
  oficial: { compra: 1595.0, venta: 1645.0, fecha: "2026-12-17" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-17T11:03:50"
};

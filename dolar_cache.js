/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-08T15:03:50
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1640.0, venta: 1660.0, fecha: "2026-12-08" },
  ccl: { compra: 1746.8, venta: 1749.1, fecha: "2026-12-08" },
  cripto: { compra: 1723.52, venta: 1747.68, fecha: "2026-12-08" },
  euroBlue: { compra: 1783.0, venta: 1804.0, fecha: "2026-12-08", ventaAnt: 1804.0, fechaAnt: "2026-12-07", varDia: 0.0 },
  euroOficial: { compra: 1734.0, venta: 1788.0, fecha: "2026-12-08", ventaAnt: 1788.0, fechaAnt: "2026-12-07", varDia: 0.0 },
  mayorista: { compra: 1612.0, venta: 1621.0, fecha: "2026-12-04" },
  mep: { compra: 1612.5, venta: 1662.9, fecha: "2026-12-08" },
  oficial: { compra: 1595.0, venta: 1645.0, fecha: "2026-12-04" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-08T15:03:50"
};

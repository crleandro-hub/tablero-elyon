/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-01T15:03:56
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1645.0, venta: 1665.0, fecha: "2026-12-01" },
  ccl: { compra: 1744.5, venta: 1745.3, fecha: "2026-12-01" },
  cripto: { compra: 1739.29, venta: 1743.62, fecha: "2026-12-01" },
  euroBlue: { compra: 1788.0, venta: 1810.0, fecha: "2026-12-01", ventaAnt: 1846.0, fechaAnt: "2026-11-30", varDia: -1.95 },
  euroOficial: { compra: 1728.0, venta: 1783.0, fecha: "2026-12-01", ventaAnt: 1791.0, fechaAnt: "2026-11-30", varDia: -0.45 },
  mayorista: { compra: 1608.0, venta: 1617.0, fecha: "2026-12-01" },
  mep: { compra: 1652.0, venta: 1653.7, fecha: "2026-12-01" },
  oficial: { compra: 1590.0, venta: 1640.0, fecha: "2026-12-01" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-01T15:03:56"
};

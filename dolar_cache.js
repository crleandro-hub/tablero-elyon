/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-02T15:03:53
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1650.0, venta: 1670.0, fecha: "2026-12-02" },
  ccl: { compra: 1740.7, venta: 1741.2, fecha: "2026-12-02" },
  cripto: { compra: 1735.73, venta: 1739.12, fecha: "2026-12-02" },
  euroBlue: { compra: 1793.0, venta: 1815.0, fecha: "2026-12-02", ventaAnt: 1810.0, fechaAnt: "2026-12-01", varDia: 0.28 },
  euroOficial: { compra: 1734.0, venta: 1788.0, fecha: "2026-12-02", ventaAnt: 1783.0, fechaAnt: "2026-12-01", varDia: 0.28 },
  mayorista: { compra: 1608.0, venta: 1617.0, fecha: "2026-12-02" },
  mep: { compra: 1650.8, venta: 1652.3, fecha: "2026-12-02" },
  oficial: { compra: 1595.0, venta: 1645.0, fecha: "2026-12-02" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-02T15:03:53"
};

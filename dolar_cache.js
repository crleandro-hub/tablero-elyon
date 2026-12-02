/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-02T17:03:50
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1650.0, venta: 1670.0, fecha: "2026-12-02" },
  ccl: { compra: 1747.4, venta: 1750.7, fecha: "2026-12-02" },
  cripto: { compra: 1727.71, venta: 1739.03, fecha: "2026-12-02" },
  euroBlue: { compra: 1793.0, venta: 1815.0, fecha: "2026-12-02", ventaAnt: 1810.0, fechaAnt: "2026-12-01", varDia: 0.28 },
  euroOficial: { compra: 1728.0, venta: 1783.0, fecha: "2026-12-02", ventaAnt: 1783.0, fechaAnt: "2026-12-01", varDia: 0.0 },
  mayorista: { compra: 1606.0, venta: 1615.0, fecha: "2026-12-02" },
  mep: { compra: 1651.7, venta: 1659.5, fecha: "2026-12-02" },
  oficial: { compra: 1590.0, venta: 1640.0, fecha: "2026-12-02" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-02T17:03:50"
};

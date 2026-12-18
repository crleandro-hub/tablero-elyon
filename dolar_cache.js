/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-18T10:04:01
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1675.0, venta: 1695.0, fecha: "2026-12-18" },
  ccl: { compra: 1742.6, venta: 1746.7, fecha: "2026-12-18" },
  cripto: { compra: 1740.4, venta: 1744.52, fecha: "2026-12-18" },
  euroBlue: { compra: 1782.0, venta: 1803.0, fecha: "2026-12-18", ventaAnt: 1823.0, fechaAnt: "2026-12-17", varDia: -1.1 },
  euroOficial: { compra: 1697.0, venta: 1750.0, fecha: "2026-12-18", ventaAnt: 1769.0, fechaAnt: "2026-12-17", varDia: -1.07 },
  mayorista: { compra: 1610.0, venta: 1619.0, fecha: "2026-12-17" },
  mep: { compra: 1638.7, venta: 1678.5, fecha: "2026-12-18" },
  oficial: { compra: 1595.0, venta: 1645.0, fecha: "2026-12-17" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-18T10:04:01"
};

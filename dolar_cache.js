/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-14T11:04:05
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1660.0, venta: 1680.0, fecha: "2026-12-14" },
  ccl: { compra: 1758.9, venta: 1761.2, fecha: "2026-12-14" },
  cripto: { compra: 1747.06, venta: 1754.36, fecha: "2026-12-14" },
  euroBlue: { compra: 1785.0, venta: 1806.0, fecha: "2026-12-14", ventaAnt: 1826.0, fechaAnt: "2026-12-11", varDia: -1.1 },
  euroOficial: { compra: 1726.0, venta: 1780.0, fecha: "2026-12-14", ventaAnt: 1799.0, fechaAnt: "2026-12-11", varDia: -1.06 },
  mayorista: { compra: 1620.0, venta: 1629.0, fecha: "2026-12-14" },
  mep: { compra: 1650.8, venta: 1665.4, fecha: "2026-12-14" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-14" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-14T11:04:05"
};

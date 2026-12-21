/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-21T17:03:52
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1685.0, venta: 1705.0, fecha: "2026-12-21" },
  ccl: { compra: 1753.4, venta: 1754.3, fecha: "2026-12-21" },
  cripto: { compra: 1749.59, venta: 1753.22, fecha: "2026-12-21" },
  euroBlue: { compra: 1793.0, venta: 1814.0, fecha: "2026-12-21", ventaAnt: 1798.0, fechaAnt: "2026-12-18", varDia: 0.89 },
  euroOficial: { compra: 1707.0, venta: 1761.0, fecha: "2026-12-21", ventaAnt: 1755.0, fechaAnt: "2026-12-18", varDia: 0.34 },
  mayorista: { compra: 1619.0, venta: 1628.0, fecha: "2026-12-21" },
  mep: { compra: 1664.8, venta: 1665.8, fecha: "2026-12-21" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-21" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-21T17:03:52"
};

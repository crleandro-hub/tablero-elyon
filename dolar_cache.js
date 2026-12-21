/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-21T14:03:53
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1685.0, venta: 1705.0, fecha: "2026-12-21" },
  ccl: { compra: 1755.7, venta: 1756.2, fecha: "2026-12-21" },
  cripto: { compra: 1750.04, venta: 1754.77, fecha: "2026-12-21" },
  euroBlue: { compra: 1793.0, venta: 1814.0, fecha: "2026-12-21", ventaAnt: 1798.0, fechaAnt: "2026-12-18", varDia: 0.89 },
  euroOficial: { compra: 1707.0, venta: 1761.0, fecha: "2026-12-21", ventaAnt: 1755.0, fechaAnt: "2026-12-18", varDia: 0.34 },
  mayorista: { compra: 1618.0, venta: 1627.0, fecha: "2026-12-21" },
  mep: { compra: 1662.7, venta: 1664.5, fecha: "2026-12-21" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-21" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-21T14:03:53"
};

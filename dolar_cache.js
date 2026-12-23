/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-23T12:03:52
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1685.0, venta: 1705.0, fecha: "2026-12-23" },
  ccl: { compra: 1755.3, venta: 1755.8, fecha: "2026-12-23" },
  cripto: { compra: 1752.31, venta: 1755.17, fecha: "2026-12-23" },
  euroBlue: { compra: 1787.0, venta: 1809.0, fecha: "2026-12-23", ventaAnt: 1814.0, fechaAnt: "2026-12-22", varDia: -0.28 },
  euroOficial: { compra: 1707.0, venta: 1761.0, fecha: "2026-12-23", ventaAnt: 1761.0, fechaAnt: "2026-12-22", varDia: 0.0 },
  mayorista: { compra: 1619.0, venta: 1628.0, fecha: "2026-12-23" },
  mep: { compra: 1665.3, venta: 1667.2, fecha: "2026-12-23" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-23" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-23T12:03:52"
};

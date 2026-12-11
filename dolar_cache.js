/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-11T17:03:48
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1660.0, venta: 1680.0, fecha: "2026-12-11" },
  ccl: { compra: 1760.8, venta: 1761.4, fecha: "2026-12-11" },
  cripto: { compra: 1755.28, venta: 1759.05, fecha: "2026-12-11" },
  euroBlue: { compra: 1804.0, venta: 1826.0, fecha: "2026-12-11", ventaAnt: 1815.0, fechaAnt: "2026-12-10", varDia: 0.61 },
  euroOficial: { compra: 1745.0, venta: 1799.0, fecha: "2026-12-11", ventaAnt: 1799.0, fechaAnt: "2026-12-10", varDia: 0.0 },
  mayorista: { compra: 1620.0, venta: 1629.0, fecha: "2026-12-11" },
  mep: { compra: 1660.4, venta: 1662.3, fecha: "2026-12-11" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-11" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-11T17:03:48"
};

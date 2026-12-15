/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-15T15:03:53
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1685.0, venta: 1705.0, fecha: "2026-12-15" },
  ccl: { compra: 1762.2, venta: 1762.6, fecha: "2026-12-15" },
  cripto: { compra: 1755.96, venta: 1760.94, fecha: "2026-12-15" },
  euroBlue: { compra: 1812.0, venta: 1833.0, fecha: "2026-12-15", ventaAnt: 1828.0, fechaAnt: "2026-12-14", varDia: 0.27 },
  euroOficial: { compra: 1726.0, venta: 1780.0, fecha: "2026-12-15", ventaAnt: 1780.0, fechaAnt: "2026-12-14", varDia: 0.0 },
  mayorista: { compra: 1620.0, venta: 1629.0, fecha: "2026-12-15" },
  mep: { compra: 1662.5, venta: 1664.1, fecha: "2026-12-15" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-15" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-15T15:03:53"
};

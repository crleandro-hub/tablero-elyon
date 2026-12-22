/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-22T10:05:12
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1685.0, venta: 1705.0, fecha: "2026-12-22" },
  ccl: { compra: 1757.6, venta: 1762.4, fecha: "2026-12-22" },
  cripto: { compra: 1751.34, venta: 1754.11, fecha: "2026-12-22" },
  euroBlue: { compra: 1793.0, venta: 1814.0, fecha: "2026-12-22", ventaAnt: 1814.0, fechaAnt: "2026-12-21", varDia: 0.0 },
  euroOficial: { compra: 1707.0, venta: 1761.0, fecha: "2026-12-22", ventaAnt: 1761.0, fechaAnt: "2026-12-21", varDia: 0.0 },
  mayorista: { compra: 1619.0, venta: 1628.0, fecha: "2026-12-21" },
  mep: { compra: 1657.3, venta: 1672.6, fecha: "2026-12-22" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-21" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-22T10:05:12"
};

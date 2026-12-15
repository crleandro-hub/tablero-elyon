/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-15T11:03:48
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1680.0, venta: 1700.0, fecha: "2026-12-15" },
  ccl: { compra: 1759.2, venta: 1764.0, fecha: "2026-12-15" },
  cripto: { compra: 1752.61, venta: 1762.65, fecha: "2026-12-15" },
  euroBlue: { compra: 1806.0, venta: 1828.0, fecha: "2026-12-15", ventaAnt: 1828.0, fechaAnt: "2026-12-14", varDia: 0.0 },
  euroOficial: { compra: 1726.0, venta: 1780.0, fecha: "2026-12-15", ventaAnt: 1780.0, fechaAnt: "2026-12-14", varDia: 0.0 },
  mayorista: { compra: 1620.0, venta: 1629.0, fecha: "2026-12-15" },
  mep: { compra: 1658.9, venta: 1672.0, fecha: "2026-12-15" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-15" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-15T11:03:48"
};

/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-10T15:03:53
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1655.0, venta: 1675.0, fecha: "2026-12-10" },
  ccl: { compra: 1756.2, venta: 1756.5, fecha: "2026-12-10" },
  cripto: { compra: 1748.92, venta: 1755.15, fecha: "2026-12-10" },
  euroBlue: { compra: 1799.0, venta: 1821.0, fecha: "2026-12-10", ventaAnt: 1821.0, fechaAnt: "2026-12-09", varDia: 0.0 },
  euroOficial: { compra: 1745.0, venta: 1799.0, fecha: "2026-12-10", ventaAnt: 1793.0, fechaAnt: "2026-12-09", varDia: 0.33 },
  mayorista: { compra: 1620.0, venta: 1629.0, fecha: "2026-12-10" },
  mep: { compra: 1657.9, venta: 1659.4, fecha: "2026-12-10" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-10" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-10T15:03:53"
};

/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-15T16:03:53
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1685.0, venta: 1705.0, fecha: "2026-12-15" },
  ccl: { compra: 1758.0, venta: 1758.4, fecha: "2026-12-15" },
  cripto: { compra: 1753.45, venta: 1762.01, fecha: "2026-12-15" },
  euroBlue: { compra: 1812.0, venta: 1833.0, fecha: "2026-12-15", ventaAnt: 1828.0, fechaAnt: "2026-12-14", varDia: 0.27 },
  euroOficial: { compra: 1720.0, venta: 1774.0, fecha: "2026-12-15", ventaAnt: 1780.0, fechaAnt: "2026-12-14", varDia: -0.34 },
  mayorista: { compra: 1616.0, venta: 1625.0, fecha: "2026-12-15" },
  mep: { compra: 1659.1, venta: 1660.7, fecha: "2026-12-15" },
  oficial: { compra: 1600.0, venta: 1650.0, fecha: "2026-12-15" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-15T16:03:53"
};

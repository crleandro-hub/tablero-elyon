/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-15T18:04:39
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1685.0, venta: 1705.0, fecha: "2026-12-15" },
  ccl: { compra: 1756.3, venta: 1759.9, fecha: "2026-12-15" },
  cripto: { compra: 1754.32, venta: 1759.82, fecha: "2026-12-15" },
  euroBlue: { compra: 1812.0, venta: 1833.0, fecha: "2026-12-15", ventaAnt: 1828.0, fechaAnt: "2026-12-14", varDia: 0.27 },
  euroOficial: { compra: 1720.0, venta: 1774.0, fecha: "2026-12-15", ventaAnt: 1780.0, fechaAnt: "2026-12-14", varDia: -0.34 },
  mayorista: { compra: 1616.0, venta: 1625.0, fecha: "2026-12-15" },
  mep: { compra: 1649.2, venta: 1672.6, fecha: "2026-12-15" },
  oficial: { compra: 1600.0, venta: 1650.0, fecha: "2026-12-15" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-15T18:04:39"
};

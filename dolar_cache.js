/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-01T11:04:34
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1660.0, venta: 1680.0, fecha: "2026-12-01" },
  ccl: { compra: 1753.6, venta: 1753.6, fecha: "2026-12-01" },
  cripto: { compra: 1748.26, venta: 1754.56, fecha: "2026-12-01" },
  euroBlue: { compra: 1804.0, venta: 1826.0, fecha: "2026-12-01", ventaAnt: 1846.0, fechaAnt: "2026-11-30", varDia: -1.08 },
  euroOficial: { compra: 1723.0, venta: 1777.0, fecha: "2026-12-01", ventaAnt: 1791.0, fechaAnt: "2026-11-30", varDia: -0.78 },
  mayorista: { compra: 1607.0, venta: 1616.0, fecha: "2026-12-01" },
  mep: { compra: 1659.9, venta: 1659.9, fecha: "2026-12-01" },
  oficial: { compra: 1585.0, venta: 1635.0, fecha: "2026-12-01" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-01T11:04:34"
};

/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-29T12:03:55
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1700.0, venta: 1720.0, fecha: "2026-12-29" },
  ccl: { compra: 1746.8, venta: 1746.8, fecha: "2026-12-29" },
  cripto: { compra: 1747.56, venta: 1751.06, fecha: "2026-12-29" },
  euroBlue: { compra: 1809.0, venta: 1830.0, fecha: "2026-12-29", ventaAnt: 1849.0, fechaAnt: "2026-12-28", varDia: -1.03 },
  euroOficial: { compra: 1707.0, venta: 1761.0, fecha: "2026-12-29", ventaAnt: 1780.0, fechaAnt: "2026-12-28", varDia: -1.07 },
  mayorista: { compra: 1621.0, venta: 1630.0, fecha: "2026-12-28" },
  mep: { compra: 1654.7, venta: 1654.7, fecha: "2026-12-29" },
  oficial: { compra: 1605.0, venta: 1655.0, fecha: "2026-12-28" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-29T12:03:55"
};

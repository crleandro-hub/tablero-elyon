/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-12-19T11:03:56
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1670.0, venta: 1690.0, fecha: "2026-12-19" },
  ccl: { compra: 1746.3, venta: 1748.2, fecha: "2026-12-19" },
  cripto: { compra: 1738.57, venta: 1742.81, fecha: "2026-12-19" },
  euroBlue: { compra: 1796.0, venta: 1817.0, fecha: "2026-12-18", ventaAnt: 1823.0, fechaAnt: "2026-12-17", varDia: -0.33 },
  euroOficial: { compra: 1720.0, venta: 1774.0, fecha: "2026-12-18", ventaAnt: 1769.0, fechaAnt: "2026-12-17", varDia: 0.28 },
  mayorista: { compra: 1616.0, venta: 1625.0, fecha: "2026-12-18" },
  mep: { compra: 1655.5, venta: 1661.3, fecha: "2026-12-19" },
  oficial: { compra: 1600.0, venta: 1650.0, fecha: "2026-12-18" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-12-19T11:03:56"
};

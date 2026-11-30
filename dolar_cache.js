/* -----------------------------------------------------------------
   dolar_cache.js  -  Grupo Elyon  |  Actualizado automaticamente
   Generado: 2026-11-30T13:03:58
   Respaldo del tipo de cambio. El tablero pide los valores EN VIVO a
   dolarapi.com en cada carga; esto se usa solo si esa consulta falla,
   para no dejar las tarjetas en N/D.
   fecha = corte de la cotizacion segun la fuente, no de la descarga
----------------------------------------------------------------- */
window.DOLAR_CACHE = {
  blue: { compra: 1660.0, venta: 1680.0, fecha: "2026-11-30" },
  ccl: { compra: 1749.4, venta: 1750.4, fecha: "2026-11-30" },
  cripto: { compra: 1739.48, venta: 1746.25, fecha: "2026-11-30" },
  euroBlue: { compra: 1824.0, venta: 1846.0, fecha: "2026-11-30", ventaAnt: 1863.0, fechaAnt: "2026-11-27", varDia: -0.91 },
  euroOficial: { compra: 1736.0, venta: 1791.0, fecha: "2026-11-30", ventaAnt: 1786.0, fechaAnt: "2026-11-27", varDia: 0.28 },
  mayorista: { compra: 1600.0, venta: 1609.0, fecha: "2026-11-30" },
  mep: { compra: 1653.1, venta: 1656.8, fecha: "2026-11-30" },
  oficial: { compra: 1580.0, venta: 1630.0, fecha: "2026-11-30" },
  fuente: "dolarapi.com · bluelytics",
  updated: "2026-11-30T13:03:58"
};

# Cuentas Claras — calculadoras financieras y laborales para Argentina

Calculadoras gratuitas, sin registro y sin publicidad, con datos oficiales actualizados (BCRA, INDEC, ARCA vía APIs públicas):
**https://gyldenn.github.io/cuentas-claras/**

| Calculadora | Para qué sirve |
|---|---|
| [Dólar hoy + conversor](https://gyldenn.github.io/cuentas-claras/dolar-hoy/) | Blue, oficial, MEP, CCL, tarjeta y cripto en vivo; pesos ↔ dólares |
| [Aguinaldo (SAC)](https://gyldenn.github.io/cuentas-claras/aguinaldo/) | Aguinaldo de junio/diciembre, completo o proporcional, bruto y neto |
| [Sueldo neto](https://gyldenn.github.io/cuentas-claras/sueldo-neto/) | De bruto a neto y de neto a bruto (jubilación, PAMI, obra social, sindicato) |
| [Horas extras](https://gyldenn.github.io/cuentas-claras/horas-extras/) | Valor de la hora normal y recargos del 50% y 100% (art. 201 LCT) |
| [Vacaciones](https://gyldenn.github.io/cuentas-claras/vacaciones/) | Días por antigüedad y cuánto se cobra con el plus vacacional |
| [Indemnización por despido](https://gyldenn.github.io/cuentas-claras/indemnizacion-por-despido/) | Liquidación final por despido sin causa, actualizada con la Ley 27.802 |
| [Monotributo](https://gyldenn.github.io/cuentas-claras/monotributo/) | Categoría, cuota mensual y margen hasta la siguiente (escala ARCA vigente) |
| [Inflación (IPC INDEC)](https://gyldenn.github.io/cuentas-claras/inflacion/) | Actualizar montos entre dos meses; inflación mensual, acumulada e interanual |
| [Alquiler (IPC / ICL)](https://gyldenn.github.io/cuentas-claras/alquiler/) | Aumento del alquiler cada 3, 4, 6 o 12 meses |
| [Plazo fijo](https://gyldenn.github.io/cuentas-claras/plazo-fijo/) | Tasas de los bancos hoy, interés ganado y rendimiento real |
| [Interés compuesto](https://gyldenn.github.io/cuentas-claras/interes-compuesto/) | Ahorro con aportes mensuales, TNA/TEA y resultado en pesos de hoy |
| [¿Cuotas o contado?](https://gyldenn.github.io/cuentas-claras/cuotas-o-contado/) | Valor actual de las cuotas y tasa implícita frente a la inflación |
| [Crédito hipotecario UVA](https://gyldenn.github.io/cuentas-claras/credito-hipotecario-uva/) | Cuota inicial, ingreso mínimo y total a pagar con la UVA de hoy |

Los cálculos se hacen en el navegador; no se guardan datos personales. Detalles y fuentes: [https://gyldenn.github.io/cuentas-claras/acerca/](https://gyldenn.github.io/cuentas-claras/acerca/).

## Feeds CSV públicos (para Google Sheets con `IMPORTDATA`)
- [https://gyldenn.github.io/cuentas-claras/data/dolar.csv](https://gyldenn.github.io/cuentas-claras/data/dolar.csv) — cotizaciones del día (actualización horaria)
- [https://gyldenn.github.io/cuentas-claras/data/dolar-historico.csv](https://gyldenn.github.io/cuentas-claras/data/dolar-historico.csv) — histórico desde 2024
- [https://gyldenn.github.io/cuentas-claras/data/inflacion.csv](https://gyldenn.github.io/cuentas-claras/data/inflacion.csv) — IPC mensual desde 2017

## Desarrollo
Sitio estático (GitHub Pages desde `/docs`). Editar `src/*.html` y correr `python3 build.py`.
Datos en vivo: dolarapi.com, api.argentinadatos.com, api.bcra.gob.ar (CORS abierto).

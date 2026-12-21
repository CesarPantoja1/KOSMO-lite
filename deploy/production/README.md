# Monitoreo de KOSMO en Oracle

La aplicación usa el proyecto Compose `kosmo` y el monitoreo usa
`kosmo-observability`. Comparten la red externa `kosmo-network`.
El túnel de KOSMO llega a Grafana por `kosmo-grafana:3000`.
El despliegue de la aplicación no actualiza el monitoreo.

## Operación

En Oracle, la raíz del monitoreo es `/opt/kosmo/observability`. Contiene
`docker-compose.observability.yml`, `deploy/production/compose.oracle.yaml`,
`observability/` y el archivo privado `.env.observability` con los valores
de Grafana. Conservar los tableros adicionales del servidor al actualizar
la configuración. Utilizar Compose con soporte para `!reset`.

Desde esa raíz, en Bash y con permisos para administrar Docker:

```bash
export COMPOSE_REMOVE_ORPHANS=false
monitor=(docker compose --env-file .env.observability -p kosmo-observability
  -f docker-compose.observability.yml -f deploy/production/compose.oracle.yaml)
"${monitor[@]}" config -q
"${monitor[@]}" --dry-run up -d
"${monitor[@]}" up -d
"${monitor[@]}" ps
curl -fsS https://grafana.cespan.dev/api/health
```

Antes de aplicar cambios, revisar que la simulación solo afecte a los
servicios del monitoreo. Para actualizar uno solo, usar por ejemplo
`"${monitor[@]}" up -d --no-deps promtail`. No usar limpieza global,
`down -v` ni `--remove-orphans` en esta instancia compartida.

## Datos y migración

- El archivo de Oracle requiere los volúmenes externos `kosmo_grafana_data`,
  `kosmo_prometheus_data`, `kosmo_loki_data` y `kosmo_tempo_data`. Si falta
  alguno, revisar el respaldo antes de iniciar. Promtail conserva sus posiciones
  en un volumen propio del proyecto de monitoreo.
- Para migrar desde el proyecto antiguo, identificar los contenedores por sus
  etiquetas de Compose y detener únicamente los siete servicios de monitoreo.
  Verificar que ningún proceso escriba en los cuatro volúmenes, respaldarlos
  y comparar las copias con los originales. Liberar los nombres de los
  contenedores antiguos antes de iniciar el proyecto nuevo, conservando los
  volúmenes. Nunca ejecutar ambos proyectos de monitoreo sobre los mismos datos.
- Promtail selecciona los nombres con prefijo `kosmo-`. Prometheus filtra
  las métricas de cAdvisor por ese mismo prefijo. Node Exporter mide el host
  completo. Los recolectores tienen acceso al host y deben administrarse
  únicamente desde este entorno de confianza.
- Confirmar los tres objetivos de Prometheus, los logs recientes en Loki,
  la disponibilidad de Tempo y el estado de las reglas en Grafana. El envío
  por correo requiere configurar SMTP aparte.

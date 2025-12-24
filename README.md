# CoinDash - Pipeline de Datos Cripto

Un pipeline ETL contenerizado que ingesta el precio de Bitcoin (a través de la API de Coinmarketcap) en tiempo real y lo almacena en PostgreSQL.

## Cómo correr el proyecto

1. Clona el repositorio.
2. Crea un archivo `.env` basado en el ejemplo (ver abajo).
3. Ejecuta:
   ```bash
   docker-compose up -d --build

## Ejemplo de `.env`

```env
POSTGRES_USER=admin
POSTGRES_PASSWORD=password123
POSTGRES_DB=coindash_data
API_URL=https://pro-api.coinmarketcap.com/v2/cryptocurrency/quotes/latest
API_KEY=tu_api_key_aqui
```

**Nota:** Obtén tu API key en [CoinMarketCap](https://coinmarketcap.com/api/).
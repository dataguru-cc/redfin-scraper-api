# Redfin Scraper API

Scrape Redfin with a JSON API. This repo has working Python examples for DataGuru's Redfin scraper APIs: Redfin Apartments Search, Redfin Property Search and Redfin Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Redfin APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Redfin Apartments Search](#redfin-apartments-search) | Search apartments and rental listings on Redfin with rent ranges, amenities, and floor plans. | $0.0012 | [https://dataguru.cc/apis/redfin-apartments/](https://dataguru.cc/apis/redfin-apartments/) |
| [Redfin Property Search](#redfin-property-search) | Search homes for sale or rent on Redfin with prices, beds, baths, and property photos. | $0.0012 | [https://dataguru.cc/apis/redfin-search/](https://dataguru.cc/apis/redfin-search/) |
| [Redfin Property Details](#redfin-property-details) | Scrape complete Redfin property details, Redfin Estimate, HOA fees, schools, tax assessment, and price history. | $0.0022 | [https://dataguru.cc/apis/redfin-property-details/](https://dataguru.cc/apis/redfin-property-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/redfin-scraper-api.git
cd redfin-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py redfin-apartments
```

## Examples

Every example covers all 3 Redfin APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O redfin.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Redfin Apartments Search

Search apartments and rental listings on Redfin with rent ranges, amenities, and floor plans.

- Endpoint: `POST https://api.dataguru.cc/api/v1/redfin/apartments`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/redfin-apartments/
- Documentation: https://dataguru.cc/documentation/redfin-apartments/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | City, ZIP, or Redfin apartments URL, e.g. Austin, TX |

**Response fields:** `target`, `url`, `community_name`, `description`, `address`, `rent_range`, `contact_phone`, `total_floor_plans`, `floor_plans`, `pet_policy`, `amenities`, `primary_photo`, `photos`, `coordinates`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/redfin/apartments" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "Austin"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "target": "string",
  "url": "https://example.com/...",
  "community_name": "string",
  "description": "string",
  "address": {
    "street_address": "string",
    "city": "string",
    "state": "string",
    "zip_code": "string",
    "full_address": "string"
  },
  "rent_range": "string",
  "contact_phone": "string",
  "total_floor_plans": 0,
  "floor_plans": [
    {
      "plan_name": "string",
      "url": "https://example.com/...",
      "beds": 0,
      "baths": 0.0,
      "sqft": 0,
      "price": "string",
      "availability": "string",
      "photo": "https://example.com/..."
    }
  ],
  "pet_policy": [
    "string"
  ],
  "amenities": [
    "string"
  ],
  "primary_photo": "https://example.com/...",
  "photos": [
    "https://example.com/..."
  ],
  "coordinates": {
    "latitude": 0.0,
    "longitude": 0.0
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Redfin Apartments Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Redfin Property Search

Search homes for sale or rent on Redfin with prices, beds, baths, and property photos.

- Endpoint: `POST https://api.dataguru.cc/api/v1/redfin/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/redfin-search/
- Documentation: https://dataguru.cc/documentation/redfin-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `listing_type` | string | no | Listing type: sale, rent, sold Default: `sale`. |
| `query` | string | yes | City, state, or ZIP, e.g. Austin, TX or 78701 |

**Response fields:** `query`, `url`, `listing_type`, `total_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/redfin/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Austin"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "url": "https://example.com/...",
  "listing_type": "string",
  "total_results": 0,
  "results": [
    {
      "property_id": "1234567890",
      "url": "https://example.com/...",
      "address": {
        "street_address": "string",
        "city": "string",
        "state": "string",
        "zip_code": "string",
        "full_address": "string"
      },
      "price": "string",
      "price_value": 0.0,
      "property_type": "string",
      "bedrooms": 0,
      "bathrooms": 0.0,
      "square_footage": 0,
      "coordinates": {
        "latitude": 0.0,
        "longitude": 0.0
      }
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Redfin Property Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Redfin Property Details

Scrape complete Redfin property details, Redfin Estimate, HOA fees, schools, tax assessment, and price history.

- Endpoint: `POST https://api.dataguru.cc/api/v1/redfin/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/redfin-property-details/
- Documentation: https://dataguru.cc/documentation/redfin-property-details/

The examples find the `property_url` with [Redfin Property Search](#redfin-property-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `property_url` | string | yes | Redfin home URL or property ID |

**Response fields:** `target`, `url`, `property_id`, `mls_id`, `title`, `description`, `address`, `listing_price`, `price_per_square_foot`, `redfin_estimate`, `days_on_redfin`, `property_type`, `status`, `specs_and_structural_data`, `amenities_and_features`, `agent_and_broker`, `schools`, `lifestyle_and_scores`, `price_history`, `tax_history`, `primary_photo`, `photos`, `coordinates`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/redfin/property-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"property_url": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "target": "string",
  "url": "https://example.com/...",
  "property_id": "1234567890",
  "mls_id": "1234567890",
  "title": "string",
  "description": "string",
  "address": {
    "street_address": "string",
    "city": "string",
    "state": "string",
    "zip_code": "string",
    "full_address": "string",
    "apn": "string"
  },
  "listing_price": 0.0,
  "price_per_square_foot": 0.0,
  "redfin_estimate": 0.0,
  "days_on_redfin": 0.0,
  "property_type": "string",
  "status": "string",
  "specs_and_structural_data": {
    "bedrooms": 0,
    "bathrooms": 0.0,
    "full_bathrooms": 0,
    "square_footage": 0,
    "lot_size_sqft": 0,
    "year_built": 0,
    "parking": {},
    "garage": {},
    "heating_and_cooling": {},
    "building_information": {}
  },
  "amenities_and_features": {
    "interior_features": {},
    "exterior_features": {},
    "appliances": {},
    "utility_information": {},
    "community_information": {}
  },
  "agent_and_broker": {
    "agent_name": "string",
    "broker_name": "string",
    "mls_source": "string",
    "mls_id": "1234567890"
  },
  "schools": [
    {
      "name": "string",
      "rating": 0,
      "rating_display": "string",
      "details": "string"
    }
  ],
  "lifestyle_and_scores": {
    "walk_score": 0.0,
    "bike_score": 0.0,
    "transit_score": 0.0,
    "neighborhood_overview": "string"
  },
  "price_history": [
    {
      "date": "2026-01-01T12:00:00Z",
      "event": "string",
      "price": 0.0,
      "source": "string"
    }
  ],
  "tax_history": [
    {
      "year": 0,
      "land_value": 0.0,
      "improvement_value": 0.0,
      "taxes_due": 0.0
    }
  ],
  "primary_photo": "https://example.com/...",
  "photos": [
    "https://example.com/..."
  ],
  "coordinates": {
    "latitude": 0.0,
    "longitude": 0.0
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Redfin Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).

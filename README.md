# Redfin Scraper API

Scrape Redfin with a JSON API. This repo has working Python examples for DataGuru's Redfin scraper APIs: Redfin Apartments Search, Redfin Property Search and Redfin Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0018 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Redfin APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Redfin Apartments Search](#redfin-apartments-search) | Search apartments and rental listings on Redfin with rent ranges, amenities, and floor plans. | $0.0018 | [https://dataguru.cc/apis/redfin-apartments/](https://dataguru.cc/apis/redfin-apartments/) |
| [Redfin Property Search](#redfin-property-search) | Search homes for sale or rent on Redfin with prices, beds, baths, and property photos. | $0.0018 | [https://dataguru.cc/apis/redfin-search/](https://dataguru.cc/apis/redfin-search/) |
| [Redfin Property Details](#redfin-property-details) | Scrape complete Redfin property details, Redfin Estimate, HOA fees, schools, tax assessment, and price history. | $0.0018 | [https://dataguru.cc/apis/redfin-property-details/](https://dataguru.cc/apis/redfin-property-details/) |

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
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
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
  "target": "https://www.redfin.com/city/30818/TX/Austin/apartments-for-rent",
  "url": "https://www.redfin.com/city/30818/TX/Austin/apartments-for-rent",
  "community_name": "Apartments for Rent in Austin, TX",
  "description": "Find apartments for rent in Austin, TX, view photos, request tours, and more. Use our Austin, TX rental filters to find an apartment you'll love.",
  "address": {
    "street_address": "",
    "city": "Austin",
    "state": "TX",
    "zip_code": "",
    "full_address": "Austin, TX"
  },
  "rent_range": "$450 - $2,168/mo",
  "contact_phone": "",
  "total_floor_plans": 41,
  "floor_plans": [
    {
      "plan_name": "Mark Embers",
      "url": "https://www.redfin.com/TX/Austin/3106-Speedway-78705/home/31411205",
      "beds": 2,
      "baths": 2.0,
      "sqft": 550,
      "price": "2 bd: $1,569",
      "availability": null,
      "photo": "https://ssl.cdn-redfin.com/photo/rent/587702e1-3c97-482e-b822-690893b09174/islphoto/genIsl.0_7.webp"
    },
    {
      "plan_name": "The Springs Garden Homes",
      "url": "https://www.redfin.com/TX/Austin/4716-Duval-Rd-78727/home/31927939",
      "beds": 2,
      "baths": 2.0,
      "sqft": 1020,
      "price": "$1,625+",
      "availability": null,
      "photo": "https://ssl.cdn-redfin.com/photo/rent/d2585926-9a1f-4a09-882c-4ff2ea263b6b/islphoto/genIsl.0_5.webp"
    },
    {
      "plan_name": "The Darby",
      "url": "https://www.redfin.com/TX/Manor/9910-Hill-Ln-78653/home/31478922",
      "beds": 1,
      "baths": 1.0,
      "sqft": 757,
      "price": "$1,128+",
      "availability": null,
      "photo": "https://ssl.cdn-redfin.com/photo/rent/4324de36-394a-4383-b6a1-ff500f039f07/islphoto/genIsl.0_4.webp"
    }
  ],
  "pet_policy": [],
  "amenities": [],
  "primary_photo": "https://ssl.cdn-redfin.com/photo/rent/587702e1-3c97-482e-b822-690893b09174/bcsphoto/genBcs.0_7.jpg",
  "photos": [
    "https://ssl.cdn-redfin.com/vLATEST/images/logos/rocket-mortgage-logo.svg",
    "https://ssl.cdn-redfin.com/photo/rent/587702e1-3c97-482e-b822-690893b09174/islphoto/genIsl.0_7.webp",
    "https://ssl.cdn-redfin.com/photo/rent/587702e1-3c97-482e-b822-690893b09174/islphoto/genIsl.1_6.webp",
    "https://ssl.cdn-redfin.com/photo/rent/587702e1-3c97-482e-b822-690893b09174/islphoto/genIsl.8_4.webp",
    "https://ssl.cdn-redfin.com/photo/rent/d2585926-9a1f-4a09-882c-4ff2ea263b6b/islphoto/genIsl.0_5.webp"
  ],
  "coordinates": {
    "latitude": null,
    "longitude": null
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
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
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
  "query": "Austin",
  "url": "https://www.redfin.com/city/30818/TX/Austin",
  "listing_type": "sale",
  "total_results": 41,
  "results": [
    {
      "property_id": "31929079",
      "url": "https://www.redfin.com/TX/Austin/12113-Black-Angus-Dr-78727/home/31929079",
      "price": "$545,000",
      "price_value": 545000.0,
      "address": {
        "street_address": "12113 Black Angus Dr",
        "city": "Austin",
        "state": "TX",
        "zip_code": "78727",
        "full_address": "12113 Black Angus Dr, Austin, TX 78727"
      },
      "property_type": "SingleFamilyResidence",
      "bedrooms": 4,
      "bathrooms": 2.5,
      "square_footage": 2174,
      "coordinates": {
        "latitude": 30.4199931,
        "longitude": -97.7302909
      }
    },
    {
      "property_id": "31216100",
      "url": "https://www.redfin.com/TX/West-Lake-Hills/434-Brady-Ln-78746/home/31216100",
      "price": "$4,100,000",
      "price_value": 4100000.0,
      "address": {
        "street_address": "434 Brady Ln",
        "city": "West Lake Hills",
        "state": "TX",
        "zip_code": "78746",
        "full_address": "434 Brady Ln, West Lake Hills, TX 78746"
      },
      "property_type": "SingleFamilyResidence",
      "bedrooms": 5,
      "bathrooms": 6.0,
      "square_footage": 4429,
      "coordinates": {
        "latitude": 30.2777693,
        "longitude": -97.7920664
      }
    },
    {
      "property_id": "31320566",
      "url": "https://www.redfin.com/TX/Austin/10304-Nolina-Cv-78759/home/31320566",
      "price": "$1,450,000",
      "price_value": 1450000.0,
      "address": {
        "street_address": "10304 Nolina Cv",
        "city": "Austin",
        "state": "TX",
        "zip_code": "78759",
        "full_address": "10304 Nolina Cv, Austin, TX 78759"
      },
      "property_type": "SingleFamilyResidence",
      "bedrooms": 5,
      "bathrooms": 5.0,
      "square_footage": 4750,
      "coordinates": {
        "latitude": 30.4138613,
        "longitude": -97.7788557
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
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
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
  "target": "https://www.redfin.com/TX/Austin/12113-Black-Angus-Dr-78727/home/31929079",
  "url": "https://www.redfin.com/TX/Austin/12113-Black-Angus-Dr-78727/home/31929079",
  "property_id": "31929079",
  "mls_id": "1420399",
  "title": "12113 Black Angus Dr, Austin, TX 78727 | MLS# 1420399 | Redfin",
  "description": "Great House. Great Neighborhood. Exceptional Location. Champions Forest is one of those established North Austin neighborhoods that buyers love discovering. Mature trees, quiet, low-traffic streets, and a genuine neighborhood feel make it easy to forget just how close you are to everything. Conveniently situated between Highway 183 and MoPac, you're just minutes from the restaurants, coffee…",
  "address": {
    "street_address": "12113 Black Angus Dr",
    "city": "Austin",
    "state": "TX",
    "zip_code": "78727",
    "full_address": "12113 Black Angus Dr, Austin, TX 78727",
    "apn": "504456"
  },
  "listing_price": 545000.0,
  "price_per_square_foot": 251.0,
  "redfin_estimate": 546117.19,
  "days_on_redfin": 1.0,
  "property_type": "SingleFamilyResidence",
  "status": "Active",
  "specs_and_structural_data": {
    "bedrooms": 4,
    "bathrooms": 2.5,
    "full_bathrooms": 2,
    "square_footage": 2174,
    "lot_size_sqft": 8912,
    "year_built": 1984,
    "parking": {
      "Features": [
        "Attached",
        "Driveway",
        "Garage",
        "Garage Door Opener",
        "Kitchen Level"
      ],
      "# of Parking (Total)": [
        "4"
      ],
      "# of Covered Spaces": [
        "2"
      ]
    },
    "garage": {
      "features": [
        "Has Garage"
      ],
      "# of Garage Spaces": [
        "2"
      ]
    },
    "heating_and_cooling": {
      "features": [
        "Has Heating"
      ],
      "Cooling": [
        "Central Air",
        "Ceiling Fan(s)",
        "Zoned"
      ],
      "Heating": [
        "Central",
        "Natural Gas",
        "Zoned"
      ]
    },
    "building_information": {
      "Stories": [
        "2"
      ],
      "Year Built Source": [
        "Public Records"
      ],
      "Roof Details": [
        "Composition"
      ],
      "Construction Details": [
        "Brick",
        "Wood Siding"
      ]
    }
  },
  "amenities_and_features": {
    "interior_features": {
      "Window Features": [
        "Double Pane Windows"
      ],
      "Flooring": [
        "Carpet",
        "Tile"
      ],
      "Other Features": [
        "Breakfast Bar",
        "Pantry"
      ]
    },
    "exterior_features": {
      "Exterior Features": [
        "Rain Gutters"
      ],
      "Patio And Porch Features": [
        "Covered",
        "Porch"
      ],
      "Fencing": [
        "Back Yard",
        "Full",
        "Gate",
        "Privacy",
        "Wood"
      ]
    },
    "appliances": {
      "Appliances": [
        "Cooktop",
        "Dryer",
        "Dishwasher",
        "Gas Water Heater",
        "Oven"
      ]
    },
    "utility_information": {
      "Utilities": [
        "Electricity Connected",
        "Fiber Optic Available",
        "Natural Gas Connected",
        "Sewer Connected",
        "Underground Utilities"
      ],
      "Sewer": [
        "Public Sewer"
      ],
      "Water Source": [
        "Public"
      ]
    },
    "community_information": {
      "Community Features": [
        "Internet Access",
        "Park",
        "Sidewalks"
      ]
    }
  },
  "agent_and_broker": {
    "agent_name": "Bradford Folk",
    "broker_name": "Horizon Realty",
    "mls_source": "Unlock MLS",
    "mls_id": "1420399"
  },
  "schools": [
    {
      "name": "Murchison Middle School",
      "rating": 8,
      "rating_display": "8/10",
      "details": "Public 6-8 • Assigned • 4.9mi"
    },
    {
      "name": "Anderson High School",
      "rating": 7,
      "rating_display": "7/10",
      "details": "Public 9-12 • Assigned • 3.3mi"
    }
  ],
  "lifestyle_and_scores": {
    "walk_score": 41.8,
    "bike_score": 51.6,
    "transit_score": 3.0,
    "neighborhood_overview": "Car requiredAlmost all errands need a carSome bikeabilityMinimal bike infrastructureMinimal transitIt is possible to get on a busLow noiseFew nearby noise sourcesLimited accessLimited walkable wellness optionsSome greenerySome trees and parks nearby"
  },
  "price_history": [
    {
      "date": "2026-12-14",
      "event": "Listed",
      "price": 545000,
      "source": "Unlock MLS"
    },
    {
      "date": "1998-03-24",
      "event": "Sold (Public Records)",
      "price": 121000,
      "source": "Public Records"
    },
    {
      "date": "1990-10-29",
      "event": "Sold (Public Records)",
      "price": 85000,
      "source": "Public Records"
    }
  ],
  "tax_history": [
    {
      "year": 2026,
      "land_value": 89717,
      "improvement_value": 384092,
      "taxes_due": 9696.43
    },
    {
      "year": 2025,
      "land_value": 89717,
      "improvement_value": 447819,
      "taxes_due": 11000.59
    },
    {
      "year": 2021,
      "land_value": 94500,
      "improvement_value": 307700,
      "taxes_due": 8754.6
    }
  ],
  "primary_photo": "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_0.jpg",
  "photos": [
    "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_0.jpg",
    "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_1_0.jpg",
    "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_2_0.jpg",
    "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_3_0.jpg",
    "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_4_0.jpg"
  ],
  "coordinates": {
    "latitude": 30.4199931,
    "longitude": -97.7302909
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).

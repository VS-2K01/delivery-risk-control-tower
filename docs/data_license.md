# Data license

The MIT license in `LICENSE` covers the **code** in this repository only.

## Olist Brazilian E-Commerce Public Dataset
- Source: Olist, published on Kaggle as "Brazilian E-Commerce Public Dataset by Olist".
- License: Creative Commons Attribution-NonCommercial-ShareAlike 4.0 (CC BY-NC-SA 4.0).
- Use here: non-commercial portfolio and education.
- **The data is not redistributed in this repo.** Download it yourself from Kaggle
  (see README "How to run"). `.gitignore` blocks `*.csv`, `data/`, and large files.
- Status of license check: [C-01: confirm on the Kaggle page and record the date checked]

## Public APIs (enrichment)
- Open-Meteo Historical Weather API: free for non-commercial use, no key. Attribution
  required: "Weather data by Open-Meteo.com". [C-06: confirm current terms]
- Nager.Date Public Holidays API: free, no key. [C-06: confirm current terms]

## Simulated data
The Kafka event stream is **replayed** from historical Olist orders with an accelerated
clock. Duplicate and out-of-order events are injected on purpose and labeled as simulated.

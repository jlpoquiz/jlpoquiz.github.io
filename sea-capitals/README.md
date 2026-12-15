# Southeast Asia without its capitals

An interactive map that asks two questions about nine Southeast Asian economies:

1. How much smaller would the economy be without its capital region?
2. How much bigger would it be if everyone were as productive as the average person in the capital region?

Each answer is paired with a well-known economy of the same size.

Live site: https://jlpoquiz.github.io/sea-capitals/

## Method

- GDP without the region = GDP × (1 − the region's share of GDP)
- GDP if everyone matched the region = GDP × (the region's GDP per person ÷ national GDP per person)
- Twin = the closest match, by 2025 GDP in current US dollars, from about 95 widely recognized economies

Regional figures come from official regional accounts for the Philippines, Indonesia, Thailand, Vietnam and Malaysia. Cambodia, Laos, Myanmar and Timor-Leste don't publish regional GDP, so their figures are estimates built from Global Data Lab's subnational income data and census populations. The page lists every source.

## Files

- `index.html`: the page (uses d3 and topojson-client from CDNs)
- `data.json`: the results, produced by `build_data.py` from the files in `inputs/`
- `sea.json`, `twins.json`, `world.json`: map shapes from Natural Earth

To rebuild the data: `python3 build_data.py`

Model and method by John Lourenze Poquiz ([jlpoquiz.github.io](https://jlpoquiz.github.io/)).

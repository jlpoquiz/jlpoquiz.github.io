"""Southeast Asia without (or as rich as) its capital region."""
import csv, json, math
import os
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inputs') + '/'
# s = capital region's share of national GDP; r = its GDP per person relative to the national average
R = {
 'PHL': dict(reg='Metro Manila', s=0.312, r=460969/186476, est=False, yr='2024 share; 2023 per person',
             src='PSA regional accounts: NCR 31.2% of GDP (2024, constant 2018 prices); per capita PHP 460,969 vs 186,476 national (2023)'),
 'IDN': dict(reg='Jakarta', s=None, r=344.3/78.62, p=10.68/281.6, est=False, yr='2024',
             src='BPS: GRDP per capita Rp344.3m vs GDP per capita Rp78.62m (2024); population 10.68m of 281.6m'),
 'THA': dict(reg='Bangkok', s=6142910/17954667, r=675979/256345, est=False, yr='2023',
             src='NESDC via NSO Statistical Yearbook: Bangkok GPP THB 6.14tn of 17.95tn; per capita THB 675,979 vs 256,345 (2023)'),
 'VNM': dict(reg='Ho Chi Minh City', s=0.235, r=8755/5026, est=False, yr='2025',
             src='HCMC and GSO estimates: 23.5% of GDP; GRDP per capita $8,755 vs $5,026 national (2025). Boundaries after the July 2025 merger with Binh Duong and Ba Ria-Vung Tau'),
 'MYS': dict(reg='Kuala Lumpur', s=265.1/1737.0, r=144898/59167, est=False, yr='2025',
             src='DOSM GDP by state: KL RM265.1bn of RM1,737.0bn (constant 2015 prices); per capita RM144,898 vs RM59,167 (2025)'),
 'KHM': dict(reg='Phnom Penh', s=None, r=math.exp(8.905-8.503), p=2281951/15552211, est=True, yr='2023 income; 2019 census',
             src='Global Data Lab subnational income per person (2023); population from the 2019 census'),
 'LAO': dict(reg='Vientiane Capital', s=None, r=math.exp(9.633-9.000), p=820924/6492228, est=True, yr='2023 income; 2015 census',
             src='Global Data Lab subnational income per person (2023); population from the 2015 census'),
 'MMR': dict(reg='Yangon', s=None, r=math.exp(9.021-8.501), p=7370010/51316756, est=True, yr='2023 income; 2024 census',
             src='Global Data Lab subnational income per person (2023); population from the 2024 census. Yangon is the largest economy; Naypyidaw is the seat of government'),
 'TLS': dict(reg='Dili', s=None, r=math.exp(9.373-8.601), p=324000/1340434, est=True, yr='2023 income; 2022 census',
             src='Global Data Lab subnational income per person (2023); population from the 2022 census'),
}
for k, v in R.items():
    if v['s'] is None: v['s'] = v['r'] * v['p']
    v['p'] = v['s'] / v['r']

# national GDP, current US$, latest year 2023-2025
cc = {r['ISO3166-1-Alpha-3']: r for r in csv.DictReader(open(RAW + 'country-codes.csv')) if r['ISO3166-1-Alpha-3']}
gdp = {}
for r in csv.DictReader(open(RAW + 'gdp.csv')):
    a3, y = r['Country Code'], int(r['Year'])
    if a3 in cc and y >= 2023 and r['Value']:
        if a3 not in gdp or y > gdp[a3][0]: gdp[a3] = (y, float(r['Value']))
name = {a3: (r.get('CLDR display name') or r['official_name_en']) for a3, r in cc.items()}
name.update({'VNM': 'Vietnam', 'LAO': 'Laos', 'KOR': 'South Korea', 'PRK': 'North Korea', 'RUS': 'Russia', 'IRN': 'Iran',
             'SYR': 'Syria', 'TZA': 'Tanzania', 'BOL': 'Bolivia', 'VEN': 'Venezuela', 'MDA': 'Moldova', 'CZE': 'Czechia',
             'COD': 'DR Congo', 'COG': 'Congo', 'TUR': 'Türkiye', 'GBR': 'United Kingdom', 'USA': 'United States',
             'HKG': 'Hong Kong', 'MAC': 'Macao', 'PSE': 'Palestine', 'CIV': "Côte d'Ivoire", 'BRN': 'Brunei', 'TLS': 'Timor-Leste'})
num = {a3: r['ISO3166-1-numeric'].zfill(3) for a3, r in cc.items() if r['ISO3166-1-numeric']}
# Taiwan is missing from World Bank data: CBC reports a 2025 current-account surplus of US$181,136m = 19.65% of GDP
gdp['TWN'] = (2025, 181136e6 / 0.1965); name['TWN'] = 'Taiwan'; num['TWN'] = '158'
# Twins come from a list of widely recognised economies, so the comparison means something to most readers
FAMILIAR = set("""USA CHN JPN DEU IND GBR FRA ITA CAN BRA RUS KOR AUS ESP MEX IDN NLD SAU TUR CHE TWN POL ARG BEL SWE IRL
AUT NOR ISR ARE SGP THA PHL VNM MYS BGD EGY NGA ZAF DNK HKG COL CHL FIN ROU CZE PRT PER NZL IRQ IRN PAK GRC KAZ QAT HUN
UKR MAR KEN ETH ECU CUB VEN LKA DOM GHA LUX CRI URY HRV NPL BGR SRB TZA LTU PAN SVN JOR MMR KHM ISL CYP JAM MLT MNG
GEO BHS LAO FJI MDV BRB BTN SYC WSM MNE TLS MCO""".split())
pool = [(a3, v[1]) for a3, v in gdp.items() if a3 in FAMILIAR]

def twins(x, exclude):
    c = sorted([(abs(math.log(g / x)), a3, g) for a3, g in pool if a3 != exclude])
    return [dict(a3=a3, n=name[a3], num=num.get(a3), g=round(g)) for _, a3, g in c[:3]]

out = {}
for a3, v in R.items():
    g = gdp[a3][1]
    lo, hi = g * (1 - v['s']), g * v['r']
    out[a3] = dict(n=name[a3], num=num[a3], reg=v['reg'], gdp=round(g), gy=gdp[a3][0], s=v['s'], r=v['r'], p=v['p'],
                   est=v['est'], yr=v['yr'], src=v['src'], lo=round(lo), hi=round(hi), tlo=twins(lo, a3), thi=twins(hi, a3),
                   rank=sorted([x for _, x in pool], reverse=True).index(g) + 1)
    print(f"{name[a3]:12s} {v['reg']:18s} share {v['s']*100:5.1f}%  pop {v['p']*100:5.1f}%  x{v['r']:.2f}  GDP ${g/1e9:7.1f}bn -> without ${lo/1e9:7.1f}bn ({out[a3]['tlo'][0]['n']} ${out[a3]['tlo'][0]['g']/1e9:.1f}bn) | as rich ${hi/1e9:8.1f}bn ({out[a3]['thi'][0]['n']} ${out[a3]['thi'][0]['g']/1e9:.1f}bn)")
json.dump(dict(c=out, n_pool=len(pool)), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data.json'), 'w'), separators=(',', ':'))
print('pool', len(pool))

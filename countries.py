# countries.py

# Полный список валют из API.
# Ключи - названия стран (и территорий) на русском и английском в нижнем регистре.
# Значения - коды валют ISO 4217.

COUNTRY_TO_CURRENCY = {
    # --- A ---
    "оаэ": "AED", "объединенные арабские эмираты": "AED", "united arab emirates": "AED", "uae": "AED", "dubai": "AED", "дубай": "AED",
    "афганистан": "AFN", "afghanistan": "AFN",
    "албания": "ALL", "albania": "ALL",
    "армения": "AMD", "armenia": "AMD",
    "нидерландские антильские острова": "ANG", "netherlands antilles": "ANG",
    "ангола": "AOA", "angola": "AOA",
    "аргентина": "ARS", "argentina": "ARS",
    "австралия": "AUD", "australia": "AUD",
    "аруба": "AWG", "aruba": "AWG",
    "азербайджан": "AZN", "azerbaijan": "AZN",
    
    # --- B ---
    "босния и герцеговина": "BAM", "bosnia and herzegovina": "BAM", "bosnia": "BAM", "босния": "BAM",
    "барбадос": "BBD", "barbados": "BBD",
    "бангладеш": "BDT", "bangladesh": "BDT",
    "болгария": "BGN", "bulgaria": "BGN",
    "бахрейн": "BHD", "bahrain": "BHD",
    "бурунди": "BIF", "burundi": "BIF",
    "бермуды": "BMD", "bermuda": "BMD",
    "бруней": "BND", "brunei": "BND",
    "боливия": "BOB", "bolivia": "BOB",
    "бразилия": "BRL", "brazil": "BRL",
    "багамы": "BSD", "bahamas": "BSD",
    "биткоин": "BTC", "bitcoin": "BTC",
    "бутан": "BTN", "bhutan": "BTN",
    "ботсвана": "BWP", "botswana": "BWP",
    "беларусь": "BYN", "belarus": "BYN", "белоруссия": "BYN",
    "белиз": "BZD", "belize": "BZD",
    
    # --- C ---
    "канада": "CAD", "canada": "CAD",
    "конго": "CDF", "congo": "CDF", "dr congo": "CDF",
    "швейцария": "CHF", "switzerland": "CHF",
    "чили": "CLP", "chile": "CLP",
    "китай": "CNY", "china": "CNY", "кнр": "CNY",
    "колумбия": "COP", "colombia": "COP",
    "коста-рика": "CRC", "costa rica": "CRC",
    "куба": "CUP", "cuba": "CUP",
    "кабо-верде": "CVE", "cape verde": "CVE",
    "чехия": "CZK", "czech republic": "CZK", "czechia": "CZK",
    
    # --- D ---
    "джибути": "DJF", "djibouti": "DJF",
    "дания": "DKK", "denmark": "DKK",
    "доминикана": "DOP", "dominican republic": "DOP", "доминиканская республика": "DOP",
    "алжир": "DZD", "algeria": "DZD",
    
    # --- E ---
    "египет": "EGP", "egypt": "EGP",
    "эритрея": "ERN", "eritrea": "ERN",
    "эфиопия": "ETB", "ethiopia": "ETB",
    "евро": "EUR", "euro": "EUR", "европа": "EUR", "europe": "EUR", "eu": "EUR", "ес": "EUR",
    # Страны Еврозоны (основные)
    "австрия": "EUR", "austria": "EUR",
    "бельгия": "EUR", "belgium": "EUR",
    "германия": "EUR", "germany": "EUR",
    "греция": "EUR", "greece": "EUR",
    "ирландия": "EUR", "ireland": "EUR",
    "испания": "EUR", "spain": "EUR",
    "италия": "EUR", "italy": "EUR",
    "кипр": "EUR", "cyprus": "EUR",
    "латвия": "EUR", "latvia": "EUR",
    "литва": "EUR", "lithuania": "EUR",
    "люксембург": "EUR", "luxembourg": "EUR",
    "мальта": "EUR", "malta": "EUR",
    "нидерланды": "EUR", "netherlands": "EUR", "голландия": "EUR",
    "португалия": "EUR", "portugal": "EUR",
    "словакия": "EUR", "slovakia": "EUR",
    "словения": "EUR", "slovenia": "EUR",
    "финляндия": "EUR", "finland": "EUR",
    "франция": "EUR", "france": "EUR",
    "эстония": "EUR", "estonia": "EUR",
    "черногория": "EUR", "montenegro": "EUR",
    
    # --- F ---
    "фиджи": "FJD", "fiji": "FJD",
    "фолклендские острова": "FKP", "falkland islands": "FKP",
    
    # --- G ---
    "великобритания": "GBP", "united kingdom": "GBP", "uk": "GBP", "англия": "GBP", "england": "GBP",
    "грузия": "GEL", "georgia": "GEL",
    "гернси": "GGP", "guernsey": "GGP",
    "гана": "GHS", "ghana": "GHS",
    "гибралтар": "GIP", "gibraltar": "GIP",
    "гамбия": "GMD", "gambia": "GMD",
    "гвинея": "GNF", "guinea": "GNF",
    "гватемала": "GTQ", "guatemala": "GTQ",
    "гайана": "GYD", "guyana": "GYD",
    
    # --- H ---
    "гонконг": "HKD", "hong kong": "HKD",
    "гондурас": "HNL", "honduras": "HNL",
    "хорватия": "HRK", "croatia": "HRK",
    "гаити": "HTG", "haiti": "HTG",
    "венгрия": "HUF", "hungary": "HUF",
    
    # --- I ---
    "индонезия": "IDR", "indonesia": "IDR", "бали": "IDR", "bali": "IDR",
    "израиль": "ILS", "israel": "ILS",
    "остров мэн": "IMP", "isle of man": "IMP",
    "индия": "INR", "india": "INR",
    "ирак": "IQD", "iraq": "IQD",
    "иран": "IRR", "iran": "IRR",
    "исландия": "ISK", "iceland": "ISK",
    
    # --- J ---
    "джерси": "JEP", "jersey": "JEP",
    "ямайка": "JMD", "jamaica": "JMD",
    "иордания": "JOD", "jordan": "JOD",
    "япония": "JPY", "japan": "JPY",
    
    # --- K ---
    "кения": "KES", "kenya": "KES",
    "кыргызстан": "KGS", "kyrgyzstan": "KGS", "киргизия": "KGS",
    "камбоджа": "KHR", "cambodia": "KHR",
    "коморские острова": "KMF", "comoros": "KMF",
    "северная корея": "KPW", "north korea": "KPW", "кндр": "KPW",
    "южная корея": "KRW", "south korea": "KRW", "корея": "KRW",
    "кувейт": "KWD", "kuwait": "KWD",
    "каймановы острова": "KYD", "cayman islands": "KYD",
    "казахстан": "KZT", "kazakhstan": "KZT",
    
    # --- L ---
    "лаос": "LAK", "laos": "LAK",
    "ливан": "LBP", "lebanon": "LBP",
    "шри-ланка": "LKR", "sri lanka": "LKR",
    "либерия": "LRD", "liberia": "LRD",
    "лесото": "LSL", "lesotho": "LSL",
    "ливия": "LYD", "libya": "LYD",
    
    # --- M ---
    "марокко": "MAD", "morocco": "MAD",
    "молдова": "MDL", "moldova": "MDL", "молдавия": "MDL",
    "мадагаскар": "MGA", "madagascar": "MGA",
    "македония": "MKD", "macedonia": "MKD", "северная македония": "MKD", "north macedonia": "MKD",
    "мьянма": "MMK", "myanmar": "MMK",
    "монголия": "MNT", "mongolia": "MNT",
    "макао": "MOP", "macau": "MOP",
    "мавритания": "MRU", "mauritania": "MRU",
    "маврикий": "MUR", "mauritius": "MUR",
    "мальдивы": "MVR", "maldives": "MVR",
    "малави": "MWK", "malawi": "MWK",
    "мексика": "MXN", "mexico": "MXN",
    "малайзия": "MYR", "malaysia": "MYR",
    "мозамбик": "MZN", "mozambique": "MZN",
    
    # --- N ---
    "намибия": "NAD", "namibia": "NAD",
    "нигерия": "NGN", "nigeria": "NGN",
    "никарагуа": "NIO", "nicaragua": "NIO",
    "норвегия": "NOK", "norway": "NOK",
    "непал": "NPR", "nepal": "NPR",
    "новая зеландия": "NZD", "new zealand": "NZD",
    
    # --- O ---
    "оман": "OMR", "oman": "OMR",
    
    # --- P ---
    "панама": "PAB", "panama": "PAB",
    "перу": "PEN", "peru": "PEN",
    "папуа — новая гвинея": "PGK", "papua new guinea": "PGK",
    "филиппины": "PHP", "philippines": "PHP",
    "пакистан": "PKR", "pakistan": "PKR",
    "польша": "PLN", "poland": "PLN",
    "парагвай": "PYG", "paraguay": "PYG",
    
    # --- Q ---
    "катар": "QAR", "qatar": "QAR",
    
    # --- R ---
    "румыния": "RON", "romania": "RON",
    "сербия": "RSD", "serbia": "RSD",
    "россия": "RUB", "russia": "RUB", "рф": "RUB",
    "руанда": "RWF", "rwanda": "RWF",
    
    # --- S ---
    "саудовская аравия": "SAR", "saudi arabia": "SAR",
    "соломоновы острова": "SBD", "solomon islands": "SBD",
    "сейшелы": "SCR", "seychelles": "SCR",
    "судан": "SDG", "sudan": "SDG",
    "швеция": "SEK", "sweden": "SEK",
    "сингапур": "SGD", "singapore": "SGD",
    "остров святой елены": "SHP", "saint helena": "SHP",
    "съерра-леоне": "SLL", "sierra leone": "SLL",
    "сомали": "SOS", "somalia": "SOS",
    "суринам": "SRD", "suriname": "SRD",
    "сан-томе и принсипи": "STD", "sao tome and principe": "STD",
    "сальвадор": "SVC", "el salvador": "SVC",
    "сирия": "SYP", "syria": "SYP",
    "эсватини": "SZL", "eswatini": "SZL", "свазиленд": "SZL", "swaziland": "SZL",
    
    # --- T ---
    "таиланд": "THB", "thailand": "THB", "тай": "THB",
    "таджикистан": "TJS", "tajikistan": "TJS",
    "туркменистан": "TMT", "turkmenistan": "TMT",
    "тунис": "TND", "tunisia": "TND",
    "тонга": "TOP", "tonga": "TOP",
    "турция": "TRY", "turkey": "TRY",
    "тринидад и тобаго": "TTD", "trinidad and tobago": "TTD",
    "тайвань": "TWD", "taiwan": "TWD",
    "танзания": "TZS", "tanzania": "TZS",
    
    # --- U ---
    "украина": "UAH", "ukraine": "UAH",
    "уганда": "UGX", "uganda": "UGX",
    "сша": "USD", "usa": "USD", "united states": "USD", "америка": "USD",
    "уругвай": "UYU", "uruguay": "UYU",
    "узбекистан": "UZS", "uzbekistan": "UZS",
    
    # --- V ---
    "венесуэла": "VES", "venezuela": "VES",
    "вьетнам": "VND", "vietnam": "VND",
    "вануату": "VUV", "vanuatu": "VUV",
    
    # --- W ---
    "самоа": "WST", "samoa": "WST",
    
    # --- X (Francs & Metals) ---
    "центральная африка": "XAF", "central african republic": "XAF", "камерун": "XAF", "cameroon": "XAF", "габон": "XAF", "gabon": "XAF",
    "восточные карибы": "XCD", "east caribbean": "XCD",
    "западная африка": "XOF", "west africa": "XOF", "сенегал": "XOF", "senegal": "XOF",
    "французская полинезия": "XPF", "french polynesia": "XPF",
    
    # --- Y ---
    "йемен": "YER", "yemen": "YER",
    
    # --- Z ---
    "юар": "ZAR", "south africa": "ZAR",
    "замбия": "ZMW", "zambia": "ZMW",
    "зимбабве": "ZWL", "zimbabwe": "ZWL"
}

def get_currency_by_country(country_input: str) -> str | None:
    """
    Ищет код валюты по названию страны (регистронезависимо).
    Возвращает код валюты (например 'USD') или None, если не найдено.
    """
    if not country_input:
        return None
        
    cleaned_input = country_input.strip().lower()
    
    # 1. Прямой поиск в словаре
    if cleaned_input in COUNTRY_TO_CURRENCY:
        return COUNTRY_TO_CURRENCY[cleaned_input]
    
    # 2. Если ввели сам код валюты (3 буквы)
    if len(cleaned_input) == 3:
        potential_code = cleaned_input.upper()
        # Можно добавить проверку на существование кода в значениях словаря
        if potential_code in COUNTRY_TO_CURRENCY.values():
            return potential_code
            
    return None

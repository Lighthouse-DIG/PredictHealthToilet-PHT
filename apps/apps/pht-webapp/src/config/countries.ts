 // Countries data with ISO-2 codes and localized names
 // Sorted alphabetically by English name, will be re-sorted by locale at runtime
 
 export interface Country {
   code: string; // ISO 3166-1 alpha-2 code
   names: {
     en: string;
     es: string;
     ca: string;
   };
 }
 
 export const countries: Country[] = [
   { code: 'AD', names: { en: 'Andorra', es: 'Andorra', ca: 'Andorra' } },
   { code: 'AE', names: { en: 'United Arab Emirates', es: 'Emiratos Árabes Unidos', ca: 'Emirats Àrabs Units' } },
   { code: 'AF', names: { en: 'Afghanistan', es: 'Afganistán', ca: 'Afganistan' } },
   { code: 'AG', names: { en: 'Antigua and Barbuda', es: 'Antigua y Barbuda', ca: 'Antigua i Barbuda' } },
   { code: 'AL', names: { en: 'Albania', es: 'Albania', ca: 'Albània' } },
   { code: 'AM', names: { en: 'Armenia', es: 'Armenia', ca: 'Armènia' } },
   { code: 'AO', names: { en: 'Angola', es: 'Angola', ca: 'Angola' } },
   { code: 'AR', names: { en: 'Argentina', es: 'Argentina', ca: 'Argentina' } },
   { code: 'AT', names: { en: 'Austria', es: 'Austria', ca: 'Àustria' } },
   { code: 'AU', names: { en: 'Australia', es: 'Australia', ca: 'Austràlia' } },
   { code: 'AZ', names: { en: 'Azerbaijan', es: 'Azerbaiyán', ca: 'Azerbaidjan' } },
   { code: 'BA', names: { en: 'Bosnia and Herzegovina', es: 'Bosnia y Herzegovina', ca: 'Bòsnia i Hercegovina' } },
   { code: 'BB', names: { en: 'Barbados', es: 'Barbados', ca: 'Barbados' } },
   { code: 'BD', names: { en: 'Bangladesh', es: 'Bangladés', ca: 'Bangladesh' } },
   { code: 'BE', names: { en: 'Belgium', es: 'Bélgica', ca: 'Bèlgica' } },
   { code: 'BF', names: { en: 'Burkina Faso', es: 'Burkina Faso', ca: 'Burkina Faso' } },
   { code: 'BG', names: { en: 'Bulgaria', es: 'Bulgaria', ca: 'Bulgària' } },
   { code: 'BH', names: { en: 'Bahrain', es: 'Baréin', ca: 'Bahrain' } },
   { code: 'BI', names: { en: 'Burundi', es: 'Burundi', ca: 'Burundi' } },
   { code: 'BJ', names: { en: 'Benin', es: 'Benín', ca: 'Benín' } },
   { code: 'BN', names: { en: 'Brunei', es: 'Brunéi', ca: 'Brunei' } },
   { code: 'BO', names: { en: 'Bolivia', es: 'Bolivia', ca: 'Bolívia' } },
   { code: 'BR', names: { en: 'Brazil', es: 'Brasil', ca: 'Brasil' } },
   { code: 'BS', names: { en: 'Bahamas', es: 'Bahamas', ca: 'Bahames' } },
   { code: 'BT', names: { en: 'Bhutan', es: 'Bután', ca: 'Bhutan' } },
   { code: 'BW', names: { en: 'Botswana', es: 'Botsuana', ca: 'Botswana' } },
   { code: 'BY', names: { en: 'Belarus', es: 'Bielorrusia', ca: 'Bielorússia' } },
   { code: 'BZ', names: { en: 'Belize', es: 'Belice', ca: 'Belize' } },
   { code: 'CA', names: { en: 'Canada', es: 'Canadá', ca: 'Canadà' } },
   { code: 'CD', names: { en: 'Democratic Republic of the Congo', es: 'República Democrática del Congo', ca: 'República Democràtica del Congo' } },
   { code: 'CF', names: { en: 'Central African Republic', es: 'República Centroafricana', ca: 'República Centreafricana' } },
   { code: 'CG', names: { en: 'Republic of the Congo', es: 'República del Congo', ca: 'República del Congo' } },
   { code: 'CH', names: { en: 'Switzerland', es: 'Suiza', ca: 'Suïssa' } },
   { code: 'CI', names: { en: 'Ivory Coast', es: 'Costa de Marfil', ca: 'Costa d\'Ivori' } },
   { code: 'CL', names: { en: 'Chile', es: 'Chile', ca: 'Xile' } },
   { code: 'CM', names: { en: 'Cameroon', es: 'Camerún', ca: 'Camerun' } },
   { code: 'CN', names: { en: 'China', es: 'China', ca: 'Xina' } },
   { code: 'CO', names: { en: 'Colombia', es: 'Colombia', ca: 'Colòmbia' } },
   { code: 'CR', names: { en: 'Costa Rica', es: 'Costa Rica', ca: 'Costa Rica' } },
   { code: 'CU', names: { en: 'Cuba', es: 'Cuba', ca: 'Cuba' } },
   { code: 'CV', names: { en: 'Cape Verde', es: 'Cabo Verde', ca: 'Cap Verd' } },
   { code: 'CY', names: { en: 'Cyprus', es: 'Chipre', ca: 'Xipre' } },
   { code: 'CZ', names: { en: 'Czech Republic', es: 'República Checa', ca: 'República Txeca' } },
   { code: 'DE', names: { en: 'Germany', es: 'Alemania', ca: 'Alemanya' } },
   { code: 'DJ', names: { en: 'Djibouti', es: 'Yibuti', ca: 'Djibouti' } },
   { code: 'DK', names: { en: 'Denmark', es: 'Dinamarca', ca: 'Dinamarca' } },
   { code: 'DM', names: { en: 'Dominica', es: 'Dominica', ca: 'Dominica' } },
   { code: 'DO', names: { en: 'Dominican Republic', es: 'República Dominicana', ca: 'República Dominicana' } },
   { code: 'DZ', names: { en: 'Algeria', es: 'Argelia', ca: 'Algèria' } },
   { code: 'EC', names: { en: 'Ecuador', es: 'Ecuador', ca: 'Equador' } },
   { code: 'EE', names: { en: 'Estonia', es: 'Estonia', ca: 'Estònia' } },
   { code: 'EG', names: { en: 'Egypt', es: 'Egipto', ca: 'Egipte' } },
   { code: 'ER', names: { en: 'Eritrea', es: 'Eritrea', ca: 'Eritrea' } },
   { code: 'ES', names: { en: 'Spain', es: 'España', ca: 'Espanya' } },
   { code: 'ET', names: { en: 'Ethiopia', es: 'Etiopía', ca: 'Etiòpia' } },
   { code: 'FI', names: { en: 'Finland', es: 'Finlandia', ca: 'Finlàndia' } },
   { code: 'FJ', names: { en: 'Fiji', es: 'Fiyi', ca: 'Fiji' } },
   { code: 'FR', names: { en: 'France', es: 'Francia', ca: 'França' } },
   { code: 'GA', names: { en: 'Gabon', es: 'Gabón', ca: 'Gabon' } },
   { code: 'GB', names: { en: 'United Kingdom', es: 'Reino Unido', ca: 'Regne Unit' } },
   { code: 'GD', names: { en: 'Grenada', es: 'Granada', ca: 'Grenada' } },
   { code: 'GE', names: { en: 'Georgia', es: 'Georgia', ca: 'Geòrgia' } },
   { code: 'GH', names: { en: 'Ghana', es: 'Ghana', ca: 'Ghana' } },
   { code: 'GM', names: { en: 'Gambia', es: 'Gambia', ca: 'Gàmbia' } },
   { code: 'GN', names: { en: 'Guinea', es: 'Guinea', ca: 'Guinea' } },
   { code: 'GQ', names: { en: 'Equatorial Guinea', es: 'Guinea Ecuatorial', ca: 'Guinea Equatorial' } },
   { code: 'GR', names: { en: 'Greece', es: 'Grecia', ca: 'Grècia' } },
   { code: 'GT', names: { en: 'Guatemala', es: 'Guatemala', ca: 'Guatemala' } },
   { code: 'GW', names: { en: 'Guinea-Bissau', es: 'Guinea-Bisáu', ca: 'Guinea Bissau' } },
   { code: 'GY', names: { en: 'Guyana', es: 'Guyana', ca: 'Guyana' } },
   { code: 'HN', names: { en: 'Honduras', es: 'Honduras', ca: 'Hondures' } },
   { code: 'HR', names: { en: 'Croatia', es: 'Croacia', ca: 'Croàcia' } },
   { code: 'HT', names: { en: 'Haiti', es: 'Haití', ca: 'Haití' } },
   { code: 'HU', names: { en: 'Hungary', es: 'Hungría', ca: 'Hongria' } },
   { code: 'ID', names: { en: 'Indonesia', es: 'Indonesia', ca: 'Indonèsia' } },
   { code: 'IE', names: { en: 'Ireland', es: 'Irlanda', ca: 'Irlanda' } },
   { code: 'IL', names: { en: 'Israel', es: 'Israel', ca: 'Israel' } },
   { code: 'IN', names: { en: 'India', es: 'India', ca: 'Índia' } },
   { code: 'IQ', names: { en: 'Iraq', es: 'Irak', ca: 'Iraq' } },
   { code: 'IR', names: { en: 'Iran', es: 'Irán', ca: 'Iran' } },
   { code: 'IS', names: { en: 'Iceland', es: 'Islandia', ca: 'Islàndia' } },
   { code: 'IT', names: { en: 'Italy', es: 'Italia', ca: 'Itàlia' } },
   { code: 'JM', names: { en: 'Jamaica', es: 'Jamaica', ca: 'Jamaica' } },
   { code: 'JO', names: { en: 'Jordan', es: 'Jordania', ca: 'Jordània' } },
   { code: 'JP', names: { en: 'Japan', es: 'Japón', ca: 'Japó' } },
   { code: 'KE', names: { en: 'Kenya', es: 'Kenia', ca: 'Kenya' } },
   { code: 'KG', names: { en: 'Kyrgyzstan', es: 'Kirguistán', ca: 'Kirguizistan' } },
   { code: 'KH', names: { en: 'Cambodia', es: 'Camboya', ca: 'Cambodja' } },
   { code: 'KI', names: { en: 'Kiribati', es: 'Kiribati', ca: 'Kiribati' } },
   { code: 'KM', names: { en: 'Comoros', es: 'Comoras', ca: 'Comores' } },
   { code: 'KN', names: { en: 'Saint Kitts and Nevis', es: 'San Cristóbal y Nieves', ca: 'Saint Kitts i Nevis' } },
   { code: 'KP', names: { en: 'North Korea', es: 'Corea del Norte', ca: 'Corea del Nord' } },
   { code: 'KR', names: { en: 'South Korea', es: 'Corea del Sur', ca: 'Corea del Sud' } },
   { code: 'KW', names: { en: 'Kuwait', es: 'Kuwait', ca: 'Kuwait' } },
   { code: 'KZ', names: { en: 'Kazakhstan', es: 'Kazajistán', ca: 'Kazakhstan' } },
   { code: 'LA', names: { en: 'Laos', es: 'Laos', ca: 'Laos' } },
   { code: 'LB', names: { en: 'Lebanon', es: 'Líbano', ca: 'Líban' } },
   { code: 'LC', names: { en: 'Saint Lucia', es: 'Santa Lucía', ca: 'Saint Lucia' } },
   { code: 'LI', names: { en: 'Liechtenstein', es: 'Liechtenstein', ca: 'Liechtenstein' } },
   { code: 'LK', names: { en: 'Sri Lanka', es: 'Sri Lanka', ca: 'Sri Lanka' } },
   { code: 'LR', names: { en: 'Liberia', es: 'Liberia', ca: 'Libèria' } },
   { code: 'LS', names: { en: 'Lesotho', es: 'Lesoto', ca: 'Lesotho' } },
   { code: 'LT', names: { en: 'Lithuania', es: 'Lituania', ca: 'Lituània' } },
   { code: 'LU', names: { en: 'Luxembourg', es: 'Luxemburgo', ca: 'Luxemburg' } },
   { code: 'LV', names: { en: 'Latvia', es: 'Letonia', ca: 'Letònia' } },
   { code: 'LY', names: { en: 'Libya', es: 'Libia', ca: 'Líbia' } },
   { code: 'MA', names: { en: 'Morocco', es: 'Marruecos', ca: 'Marroc' } },
   { code: 'MC', names: { en: 'Monaco', es: 'Mónaco', ca: 'Mònaco' } },
   { code: 'MD', names: { en: 'Moldova', es: 'Moldavia', ca: 'Moldàvia' } },
   { code: 'ME', names: { en: 'Montenegro', es: 'Montenegro', ca: 'Montenegro' } },
   { code: 'MG', names: { en: 'Madagascar', es: 'Madagascar', ca: 'Madagascar' } },
   { code: 'MH', names: { en: 'Marshall Islands', es: 'Islas Marshall', ca: 'Illes Marshall' } },
   { code: 'MK', names: { en: 'North Macedonia', es: 'Macedonia del Norte', ca: 'Macedònia del Nord' } },
   { code: 'ML', names: { en: 'Mali', es: 'Malí', ca: 'Mali' } },
   { code: 'MM', names: { en: 'Myanmar', es: 'Myanmar', ca: 'Myanmar' } },
   { code: 'MN', names: { en: 'Mongolia', es: 'Mongolia', ca: 'Mongòlia' } },
   { code: 'MR', names: { en: 'Mauritania', es: 'Mauritania', ca: 'Mauritània' } },
   { code: 'MT', names: { en: 'Malta', es: 'Malta', ca: 'Malta' } },
   { code: 'MU', names: { en: 'Mauritius', es: 'Mauricio', ca: 'Maurici' } },
   { code: 'MV', names: { en: 'Maldives', es: 'Maldivas', ca: 'Maldives' } },
   { code: 'MW', names: { en: 'Malawi', es: 'Malaui', ca: 'Malawi' } },
   { code: 'MX', names: { en: 'Mexico', es: 'México', ca: 'Mèxic' } },
   { code: 'MY', names: { en: 'Malaysia', es: 'Malasia', ca: 'Malàisia' } },
   { code: 'MZ', names: { en: 'Mozambique', es: 'Mozambique', ca: 'Moçambic' } },
   { code: 'NA', names: { en: 'Namibia', es: 'Namibia', ca: 'Namíbia' } },
   { code: 'NE', names: { en: 'Niger', es: 'Níger', ca: 'Níger' } },
   { code: 'NG', names: { en: 'Nigeria', es: 'Nigeria', ca: 'Nigèria' } },
   { code: 'NI', names: { en: 'Nicaragua', es: 'Nicaragua', ca: 'Nicaragua' } },
   { code: 'NL', names: { en: 'Netherlands', es: 'Países Bajos', ca: 'Països Baixos' } },
   { code: 'NO', names: { en: 'Norway', es: 'Noruega', ca: 'Noruega' } },
   { code: 'NP', names: { en: 'Nepal', es: 'Nepal', ca: 'Nepal' } },
   { code: 'NR', names: { en: 'Nauru', es: 'Nauru', ca: 'Nauru' } },
   { code: 'NZ', names: { en: 'New Zealand', es: 'Nueva Zelanda', ca: 'Nova Zelanda' } },
   { code: 'OM', names: { en: 'Oman', es: 'Omán', ca: 'Oman' } },
   { code: 'PA', names: { en: 'Panama', es: 'Panamá', ca: 'Panamà' } },
   { code: 'PE', names: { en: 'Peru', es: 'Perú', ca: 'Perú' } },
   { code: 'PG', names: { en: 'Papua New Guinea', es: 'Papúa Nueva Guinea', ca: 'Papua Nova Guinea' } },
   { code: 'PH', names: { en: 'Philippines', es: 'Filipinas', ca: 'Filipines' } },
   { code: 'PK', names: { en: 'Pakistan', es: 'Pakistán', ca: 'Pakistan' } },
   { code: 'PL', names: { en: 'Poland', es: 'Polonia', ca: 'Polònia' } },
   { code: 'PT', names: { en: 'Portugal', es: 'Portugal', ca: 'Portugal' } },
   { code: 'PW', names: { en: 'Palau', es: 'Palaos', ca: 'Palau' } },
   { code: 'PY', names: { en: 'Paraguay', es: 'Paraguay', ca: 'Paraguai' } },
   { code: 'QA', names: { en: 'Qatar', es: 'Catar', ca: 'Qatar' } },
   { code: 'RO', names: { en: 'Romania', es: 'Rumanía', ca: 'Romania' } },
   { code: 'RS', names: { en: 'Serbia', es: 'Serbia', ca: 'Sèrbia' } },
   { code: 'RU', names: { en: 'Russia', es: 'Rusia', ca: 'Rússia' } },
   { code: 'RW', names: { en: 'Rwanda', es: 'Ruanda', ca: 'Ruanda' } },
   { code: 'SA', names: { en: 'Saudi Arabia', es: 'Arabia Saudita', ca: 'Aràbia Saudita' } },
   { code: 'SB', names: { en: 'Solomon Islands', es: 'Islas Salomón', ca: 'Illes Salomó' } },
   { code: 'SC', names: { en: 'Seychelles', es: 'Seychelles', ca: 'Seychelles' } },
   { code: 'SD', names: { en: 'Sudan', es: 'Sudán', ca: 'Sudan' } },
   { code: 'SE', names: { en: 'Sweden', es: 'Suecia', ca: 'Suècia' } },
   { code: 'SG', names: { en: 'Singapore', es: 'Singapur', ca: 'Singapur' } },
   { code: 'SI', names: { en: 'Slovenia', es: 'Eslovenia', ca: 'Eslovènia' } },
   { code: 'SK', names: { en: 'Slovakia', es: 'Eslovaquia', ca: 'Eslovàquia' } },
   { code: 'SL', names: { en: 'Sierra Leone', es: 'Sierra Leona', ca: 'Sierra Leone' } },
   { code: 'SM', names: { en: 'San Marino', es: 'San Marino', ca: 'San Marino' } },
   { code: 'SN', names: { en: 'Senegal', es: 'Senegal', ca: 'Senegal' } },
   { code: 'SO', names: { en: 'Somalia', es: 'Somalia', ca: 'Somàlia' } },
   { code: 'SR', names: { en: 'Suriname', es: 'Surinam', ca: 'Surinam' } },
   { code: 'SS', names: { en: 'South Sudan', es: 'Sudán del Sur', ca: 'Sudan del Sud' } },
   { code: 'ST', names: { en: 'São Tomé and Príncipe', es: 'Santo Tomé y Príncipe', ca: 'São Tomé i Príncipe' } },
   { code: 'SV', names: { en: 'El Salvador', es: 'El Salvador', ca: 'El Salvador' } },
   { code: 'SY', names: { en: 'Syria', es: 'Siria', ca: 'Síria' } },
   { code: 'SZ', names: { en: 'Eswatini', es: 'Esuatini', ca: 'Eswatini' } },
   { code: 'TD', names: { en: 'Chad', es: 'Chad', ca: 'Txad' } },
   { code: 'TG', names: { en: 'Togo', es: 'Togo', ca: 'Togo' } },
   { code: 'TH', names: { en: 'Thailand', es: 'Tailandia', ca: 'Tailàndia' } },
   { code: 'TJ', names: { en: 'Tajikistan', es: 'Tayikistán', ca: 'Tadjikistan' } },
   { code: 'TL', names: { en: 'Timor-Leste', es: 'Timor Oriental', ca: 'Timor Oriental' } },
   { code: 'TM', names: { en: 'Turkmenistan', es: 'Turkmenistán', ca: 'Turkmenistan' } },
   { code: 'TN', names: { en: 'Tunisia', es: 'Túnez', ca: 'Tunísia' } },
   { code: 'TO', names: { en: 'Tonga', es: 'Tonga', ca: 'Tonga' } },
   { code: 'TR', names: { en: 'Turkey', es: 'Turquía', ca: 'Turquia' } },
   { code: 'TT', names: { en: 'Trinidad and Tobago', es: 'Trinidad y Tobago', ca: 'Trinitat i Tobago' } },
   { code: 'TV', names: { en: 'Tuvalu', es: 'Tuvalu', ca: 'Tuvalu' } },
   { code: 'TW', names: { en: 'Taiwan', es: 'Taiwán', ca: 'Taiwan' } },
   { code: 'TZ', names: { en: 'Tanzania', es: 'Tanzania', ca: 'Tanzània' } },
   { code: 'UA', names: { en: 'Ukraine', es: 'Ucrania', ca: 'Ucraïna' } },
   { code: 'UG', names: { en: 'Uganda', es: 'Uganda', ca: 'Uganda' } },
   { code: 'US', names: { en: 'United States', es: 'Estados Unidos', ca: 'Estats Units' } },
   { code: 'UY', names: { en: 'Uruguay', es: 'Uruguay', ca: 'Uruguai' } },
   { code: 'UZ', names: { en: 'Uzbekistan', es: 'Uzbekistán', ca: 'Uzbekistan' } },
   { code: 'VA', names: { en: 'Vatican City', es: 'Ciudad del Vaticano', ca: 'Ciutat del Vaticà' } },
   { code: 'VC', names: { en: 'Saint Vincent and the Grenadines', es: 'San Vicente y las Granadinas', ca: 'Saint Vincent i les Grenadines' } },
   { code: 'VE', names: { en: 'Venezuela', es: 'Venezuela', ca: 'Veneçuela' } },
   { code: 'VN', names: { en: 'Vietnam', es: 'Vietnam', ca: 'Vietnam' } },
   { code: 'VU', names: { en: 'Vanuatu', es: 'Vanuatu', ca: 'Vanuatu' } },
   { code: 'WS', names: { en: 'Samoa', es: 'Samoa', ca: 'Samoa' } },
   { code: 'YE', names: { en: 'Yemen', es: 'Yemen', ca: 'Iemen' } },
   { code: 'ZA', names: { en: 'South Africa', es: 'Sudáfrica', ca: 'Sud-àfrica' } },
   { code: 'ZM', names: { en: 'Zambia', es: 'Zambia', ca: 'Zàmbia' } },
   { code: 'ZW', names: { en: 'Zimbabwe', es: 'Zimbabue', ca: 'Zimbabwe' } },
 ];
 
 export type LanguageCode = 'en' | 'es' | 'ca';
 
 export function getCountryName(code: string, language: LanguageCode): string | undefined {
   const country = countries.find(c => c.code === code);
   return country?.names[language];
 }
 
 export function getCountriesSortedByLocale(language: LanguageCode): Country[] {
   return [...countries].sort((a, b) => 
     a.names[language].localeCompare(b.names[language], language)
   );
 }

export interface SpainCity {
    code: string;
    names: {
        en: string;
        es: string;
        ca: string;
    };
}

export interface ClimateShelter {
  id: string;
    name: string;
    address: string;
    latitude: number;
    longitude: number;
    openHours: string;
    hasWater: boolean;
}

export interface SpainState {
    code: string;
    names: {
        en: string;
        es: string;
        ca: string;
    };
    cities: SpainCity[];
    shelters: ClimateShelter[];
}

export const spainStates: SpainState[] = [
  {
    "code": "08",
    "names": {
      "en": "Barcelona",
      "es": "Barcelona",
      "ca": "Barcelona"
    },
    "cities": [
      {
        "code": "001",
        "names": {
          "en": "Abrera",
          "es": "Abrera",
          "ca": "Abrera"
        }
      },
      {
        "code": "002",
        "names": {
          "en": "Aguilar de Segarra",
          "es": "Aguilar de Segarra",
          "ca": "Aguilar de Segarra"
        }
      },
      {
        "code": "014",
        "names": {
          "en": "Aiguafreda",
          "es": "Aiguafreda",
          "ca": "Aiguafreda"
        }
      },
      {
        "code": "003",
        "names": {
          "en": "Alella",
          "es": "Alella",
          "ca": "Alella"
        }
      },
      {
        "code": "004",
        "names": {
          "en": "Alpens",
          "es": "Alpens",
          "ca": "Alpens"
        }
      },
      {
        "code": "005",
        "names": {
          "en": "Ametlla del Vallès, L'",
          "es": "Ametlla del Vallès, L'",
          "ca": "Ametlla del Vallès, L'"
        }
      },
      {
        "code": "006",
        "names": {
          "en": "Arenys de Mar",
          "es": "Arenys de Mar",
          "ca": "Arenys de Mar"
        }
      },
      {
        "code": "007",
        "names": {
          "en": "Arenys de Munt",
          "es": "Arenys de Munt",
          "ca": "Arenys de Munt"
        }
      },
      {
        "code": "008",
        "names": {
          "en": "Argençola",
          "es": "Argençola",
          "ca": "Argençola"
        }
      },
      {
        "code": "009",
        "names": {
          "en": "Argentona",
          "es": "Argentona",
          "ca": "Argentona"
        }
      },
      {
        "code": "010",
        "names": {
          "en": "Artés",
          "es": "Artés",
          "ca": "Artés"
        }
      },
      {
        "code": "011",
        "names": {
          "en": "Avià",
          "es": "Avià",
          "ca": "Avià"
        }
      },
      {
        "code": "012",
        "names": {
          "en": "Avinyó",
          "es": "Avinyó",
          "ca": "Avinyó"
        }
      },
      {
        "code": "013",
        "names": {
          "en": "Avinyonet del Penedès",
          "es": "Avinyonet del Penedès",
          "ca": "Avinyonet del Penedès"
        }
      },
      {
        "code": "015",
        "names": {
          "en": "Badalona",
          "es": "Badalona",
          "ca": "Badalona"
        }
      },
      {
        "code": "904",
        "names": {
          "en": "Badia del Vallès",
          "es": "Badia del Vallès",
          "ca": "Badia del Vallès"
        }
      },
      {
        "code": "016",
        "names": {
          "en": "Bagà",
          "es": "Bagà",
          "ca": "Bagà"
        }
      },
      {
        "code": "017",
        "names": {
          "en": "Balenyà",
          "es": "Balenyà",
          "ca": "Balenyà"
        }
      },
      {
        "code": "018",
        "names": {
          "en": "Balsareny",
          "es": "Balsareny",
          "ca": "Balsareny"
        }
      },
      {
        "code": "252",
        "names": {
          "en": "Barberà del Vallès",
          "es": "Barberà del Vallès",
          "ca": "Barberà del Vallès"
        }
      },
      {
        "code": "019",
        "names": {
          "en": "Barcelona",
          "es": "Barcelona",
          "ca": "Barcelona"
        }
      },
      {
        "code": "020",
        "names": {
          "en": "Begues",
          "es": "Begues",
          "ca": "Begues"
        }
      },
      {
        "code": "021",
        "names": {
          "en": "Bellprat",
          "es": "Bellprat",
          "ca": "Bellprat"
        }
      },
      {
        "code": "022",
        "names": {
          "en": "Berga",
          "es": "Berga",
          "ca": "Berga"
        }
      },
      {
        "code": "023",
        "names": {
          "en": "Bigues i Riells del Fai",
          "es": "Bigues i Riells del Fai",
          "ca": "Bigues i Riells del Fai"
        }
      },
      {
        "code": "024",
        "names": {
          "en": "Borredà",
          "es": "Borredà",
          "ca": "Borredà"
        }
      },
      {
        "code": "025",
        "names": {
          "en": "Bruc, El",
          "es": "Bruc, El",
          "ca": "Bruc, El"
        }
      },
      {
        "code": "026",
        "names": {
          "en": "Brull, El",
          "es": "Brull, El",
          "ca": "Brull, El"
        }
      },
      {
        "code": "027",
        "names": {
          "en": "Cabanyes, Les",
          "es": "Cabanyes, Les",
          "ca": "Cabanyes, Les"
        }
      },
      {
        "code": "028",
        "names": {
          "en": "Cabrera d'Anoia",
          "es": "Cabrera d'Anoia",
          "ca": "Cabrera d'Anoia"
        }
      },
      {
        "code": "029",
        "names": {
          "en": "Cabrera de Mar",
          "es": "Cabrera de Mar",
          "ca": "Cabrera de Mar"
        }
      },
      {
        "code": "030",
        "names": {
          "en": "Cabrils",
          "es": "Cabrils",
          "ca": "Cabrils"
        }
      },
      {
        "code": "031",
        "names": {
          "en": "Calaf",
          "es": "Calaf",
          "ca": "Calaf"
        }
      },
      {
        "code": "034",
        "names": {
          "en": "Calders",
          "es": "Calders",
          "ca": "Calders"
        }
      },
      {
        "code": "033",
        "names": {
          "en": "Caldes de Montbui",
          "es": "Caldes de Montbui",
          "ca": "Caldes de Montbui"
        }
      },
      {
        "code": "032",
        "names": {
          "en": "Caldes d'Estrac",
          "es": "Caldes d'Estrac",
          "ca": "Caldes d'Estrac"
        }
      },
      {
        "code": "035",
        "names": {
          "en": "Calella",
          "es": "Calella",
          "ca": "Calella"
        }
      },
      {
        "code": "037",
        "names": {
          "en": "Calldetenes",
          "es": "Calldetenes",
          "ca": "Calldetenes"
        }
      },
      {
        "code": "038",
        "names": {
          "en": "Callús",
          "es": "Callús",
          "ca": "Callús"
        }
      },
      {
        "code": "036",
        "names": {
          "en": "Calonge de Segarra",
          "es": "Calonge de Segarra",
          "ca": "Calonge de Segarra"
        }
      },
      {
        "code": "039",
        "names": {
          "en": "Campins",
          "es": "Campins",
          "ca": "Campins"
        }
      },
      {
        "code": "040",
        "names": {
          "en": "Canet de Mar",
          "es": "Canet de Mar",
          "ca": "Canet de Mar"
        }
      },
      {
        "code": "041",
        "names": {
          "en": "Canovelles",
          "es": "Canovelles",
          "ca": "Canovelles"
        }
      },
      {
        "code": "042",
        "names": {
          "en": "Cànoves i Samalús",
          "es": "Cànoves i Samalús",
          "ca": "Cànoves i Samalús"
        }
      },
      {
        "code": "043",
        "names": {
          "en": "Canyelles",
          "es": "Canyelles",
          "ca": "Canyelles"
        }
      },
      {
        "code": "044",
        "names": {
          "en": "Capellades",
          "es": "Capellades",
          "ca": "Capellades"
        }
      },
      {
        "code": "045",
        "names": {
          "en": "Capolat",
          "es": "Capolat",
          "ca": "Capolat"
        }
      },
      {
        "code": "046",
        "names": {
          "en": "Cardedeu",
          "es": "Cardedeu",
          "ca": "Cardedeu"
        }
      },
      {
        "code": "047",
        "names": {
          "en": "Cardona",
          "es": "Cardona",
          "ca": "Cardona"
        }
      },
      {
        "code": "048",
        "names": {
          "en": "Carme",
          "es": "Carme",
          "ca": "Carme"
        }
      },
      {
        "code": "049",
        "names": {
          "en": "Casserres",
          "es": "Casserres",
          "ca": "Casserres"
        }
      },
      {
        "code": "057",
        "names": {
          "en": "Castell de l'Areny",
          "es": "Castell de l'Areny",
          "ca": "Castell de l'Areny"
        }
      },
      {
        "code": "052",
        "names": {
          "en": "Castellar de n'Hug",
          "es": "Castellar de n'Hug",
          "ca": "Castellar de n'Hug"
        }
      },
      {
        "code": "050",
        "names": {
          "en": "Castellar del Riu",
          "es": "Castellar del Riu",
          "ca": "Castellar del Riu"
        }
      },
      {
        "code": "051",
        "names": {
          "en": "Castellar del Vallès",
          "es": "Castellar del Vallès",
          "ca": "Castellar del Vallès"
        }
      },
      {
        "code": "053",
        "names": {
          "en": "Castellbell i el Vilar",
          "es": "Castellbell i el Vilar",
          "ca": "Castellbell i el Vilar"
        }
      },
      {
        "code": "054",
        "names": {
          "en": "Castellbisbal",
          "es": "Castellbisbal",
          "ca": "Castellbisbal"
        }
      },
      {
        "code": "055",
        "names": {
          "en": "Castellcir",
          "es": "Castellcir",
          "ca": "Castellcir"
        }
      },
      {
        "code": "056",
        "names": {
          "en": "Castelldefels",
          "es": "Castelldefels",
          "ca": "Castelldefels"
        }
      },
      {
        "code": "058",
        "names": {
          "en": "Castellet i la Gornal",
          "es": "Castellet i la Gornal",
          "ca": "Castellet i la Gornal"
        }
      },
      {
        "code": "060",
        "names": {
          "en": "Castellfollit de Riubregós",
          "es": "Castellfollit de Riubregós",
          "ca": "Castellfollit de Riubregós"
        }
      },
      {
        "code": "059",
        "names": {
          "en": "Castellfollit del Boix",
          "es": "Castellfollit del Boix",
          "ca": "Castellfollit del Boix"
        }
      },
      {
        "code": "061",
        "names": {
          "en": "Castellgalí",
          "es": "Castellgalí",
          "ca": "Castellgalí"
        }
      },
      {
        "code": "062",
        "names": {
          "en": "Castellnou de Bages",
          "es": "Castellnou de Bages",
          "ca": "Castellnou de Bages"
        }
      },
      {
        "code": "063",
        "names": {
          "en": "Castellolí",
          "es": "Castellolí",
          "ca": "Castellolí"
        }
      },
      {
        "code": "064",
        "names": {
          "en": "Castellterçol",
          "es": "Castellterçol",
          "ca": "Castellterçol"
        }
      },
      {
        "code": "065",
        "names": {
          "en": "Castellví de la Marca",
          "es": "Castellví de la Marca",
          "ca": "Castellví de la Marca"
        }
      },
      {
        "code": "066",
        "names": {
          "en": "Castellví de Rosanes",
          "es": "Castellví de Rosanes",
          "ca": "Castellví de Rosanes"
        }
      },
      {
        "code": "067",
        "names": {
          "en": "Centelles",
          "es": "Centelles",
          "ca": "Centelles"
        }
      },
      {
        "code": "268",
        "names": {
          "en": "Cercs",
          "es": "Cercs",
          "ca": "Cercs"
        }
      },
      {
        "code": "266",
        "names": {
          "en": "Cerdanyola del Vallès",
          "es": "Cerdanyola del Vallès",
          "ca": "Cerdanyola del Vallès"
        }
      },
      {
        "code": "068",
        "names": {
          "en": "Cervelló",
          "es": "Cervelló",
          "ca": "Cervelló"
        }
      },
      {
        "code": "069",
        "names": {
          "en": "Collbató",
          "es": "Collbató",
          "ca": "Collbató"
        }
      },
      {
        "code": "070",
        "names": {
          "en": "Collsuspina",
          "es": "Collsuspina",
          "ca": "Collsuspina"
        }
      },
      {
        "code": "071",
        "names": {
          "en": "Copons",
          "es": "Copons",
          "ca": "Copons"
        }
      },
      {
        "code": "072",
        "names": {
          "en": "Corbera de Llobregat",
          "es": "Corbera de Llobregat",
          "ca": "Corbera de Llobregat"
        }
      },
      {
        "code": "073",
        "names": {
          "en": "Cornellà de Llobregat",
          "es": "Cornellà de Llobregat",
          "ca": "Cornellà de Llobregat"
        }
      },
      {
        "code": "074",
        "names": {
          "en": "Cubelles",
          "es": "Cubelles",
          "ca": "Cubelles"
        }
      },
      {
        "code": "075",
        "names": {
          "en": "Dosrius",
          "es": "Dosrius",
          "ca": "Dosrius"
        }
      },
      {
        "code": "076",
        "names": {
          "en": "Esparreguera",
          "es": "Esparreguera",
          "ca": "Esparreguera"
        }
      },
      {
        "code": "077",
        "names": {
          "en": "Esplugues de Llobregat",
          "es": "Esplugues de Llobregat",
          "ca": "Esplugues de Llobregat"
        }
      },
      {
        "code": "078",
        "names": {
          "en": "Espunyola, L'",
          "es": "Espunyola, L'",
          "ca": "Espunyola, L'"
        }
      },
      {
        "code": "254",
        "names": {
          "en": "Esquirol, L'",
          "es": "Esquirol, L'",
          "ca": "Esquirol, L'"
        }
      },
      {
        "code": "079",
        "names": {
          "en": "Estany, L'",
          "es": "Estany, L'",
          "ca": "Estany, L'"
        }
      },
      {
        "code": "134",
        "names": {
          "en": "Figaró-Montmany",
          "es": "Figaró-Montmany",
          "ca": "Figaró-Montmany"
        }
      },
      {
        "code": "080",
        "names": {
          "en": "Fígols",
          "es": "Fígols",
          "ca": "Fígols"
        }
      },
      {
        "code": "082",
        "names": {
          "en": "Fogars de la Selva",
          "es": "Fogars de la Selva",
          "ca": "Fogars de la Selva"
        }
      },
      {
        "code": "081",
        "names": {
          "en": "Fogars de Montclús",
          "es": "Fogars de Montclús",
          "ca": "Fogars de Montclús"
        }
      },
      {
        "code": "083",
        "names": {
          "en": "Folgueroles",
          "es": "Folgueroles",
          "ca": "Folgueroles"
        }
      },
      {
        "code": "084",
        "names": {
          "en": "Fonollosa",
          "es": "Fonollosa",
          "ca": "Fonollosa"
        }
      },
      {
        "code": "085",
        "names": {
          "en": "Font-rubí",
          "es": "Font-rubí",
          "ca": "Font-rubí"
        }
      },
      {
        "code": "086",
        "names": {
          "en": "Franqueses del Vallès, Les",
          "es": "Franqueses del Vallès, Les",
          "ca": "Franqueses del Vallès, Les"
        }
      },
      {
        "code": "090",
        "names": {
          "en": "Gaià",
          "es": "Gaià",
          "ca": "Gaià"
        }
      },
      {
        "code": "087",
        "names": {
          "en": "Gallifa",
          "es": "Gallifa",
          "ca": "Gallifa"
        }
      },
      {
        "code": "088",
        "names": {
          "en": "Garriga, La",
          "es": "Garriga, La",
          "ca": "Garriga, La"
        }
      },
      {
        "code": "089",
        "names": {
          "en": "Gavà",
          "es": "Gavà",
          "ca": "Gavà"
        }
      },
      {
        "code": "091",
        "names": {
          "en": "Gelida",
          "es": "Gelida",
          "ca": "Gelida"
        }
      },
      {
        "code": "092",
        "names": {
          "en": "Gironella",
          "es": "Gironella",
          "ca": "Gironella"
        }
      },
      {
        "code": "093",
        "names": {
          "en": "Gisclareny",
          "es": "Gisclareny",
          "ca": "Gisclareny"
        }
      },
      {
        "code": "094",
        "names": {
          "en": "Granada, La",
          "es": "Granada, La",
          "ca": "Granada, La"
        }
      },
      {
        "code": "095",
        "names": {
          "en": "Granera",
          "es": "Granera",
          "ca": "Granera"
        }
      },
      {
        "code": "096",
        "names": {
          "en": "Granollers",
          "es": "Granollers",
          "ca": "Granollers"
        }
      },
      {
        "code": "097",
        "names": {
          "en": "Gualba",
          "es": "Gualba",
          "ca": "Gualba"
        }
      },
      {
        "code": "099",
        "names": {
          "en": "Guardiola de Berguedà",
          "es": "Guardiola de Berguedà",
          "ca": "Guardiola de Berguedà"
        }
      },
      {
        "code": "100",
        "names": {
          "en": "Gurb",
          "es": "Gurb",
          "ca": "Gurb"
        }
      },
      {
        "code": "101",
        "names": {
          "en": "Hospitalet de Llobregat, L'",
          "es": "Hospitalet de Llobregat, L'",
          "ca": "Hospitalet de Llobregat, L'"
        }
      },
      {
        "code": "162",
        "names": {
          "en": "Hostalets de Pierola, Els",
          "es": "Hostalets de Pierola, Els",
          "ca": "Hostalets de Pierola, Els"
        }
      },
      {
        "code": "102",
        "names": {
          "en": "Igualada",
          "es": "Igualada",
          "ca": "Igualada"
        }
      },
      {
        "code": "103",
        "names": {
          "en": "Jorba",
          "es": "Jorba",
          "ca": "Jorba"
        }
      },
      {
        "code": "104",
        "names": {
          "en": "Llacuna, La",
          "es": "Llacuna, La",
          "ca": "Llacuna, La"
        }
      },
      {
        "code": "105",
        "names": {
          "en": "Llagosta, La",
          "es": "Llagosta, La",
          "ca": "Llagosta, La"
        }
      },
      {
        "code": "107",
        "names": {
          "en": "Lliçà d'Amunt",
          "es": "Lliçà d'Amunt",
          "ca": "Lliçà d'Amunt"
        }
      },
      {
        "code": "108",
        "names": {
          "en": "Lliçà de Vall",
          "es": "Lliçà de Vall",
          "ca": "Lliçà de Vall"
        }
      },
      {
        "code": "106",
        "names": {
          "en": "Llinars del Vallès",
          "es": "Llinars del Vallès",
          "ca": "Llinars del Vallès"
        }
      },
      {
        "code": "109",
        "names": {
          "en": "Lluçà",
          "es": "Lluçà",
          "ca": "Lluçà"
        }
      },
      {
        "code": "110",
        "names": {
          "en": "Malgrat de Mar",
          "es": "Malgrat de Mar",
          "ca": "Malgrat de Mar"
        }
      },
      {
        "code": "111",
        "names": {
          "en": "Malla",
          "es": "Malla",
          "ca": "Malla"
        }
      },
      {
        "code": "112",
        "names": {
          "en": "Manlleu",
          "es": "Manlleu",
          "ca": "Manlleu"
        }
      },
      {
        "code": "113",
        "names": {
          "en": "Manresa",
          "es": "Manresa",
          "ca": "Manresa"
        }
      },
      {
        "code": "242",
        "names": {
          "en": "Marganell",
          "es": "Marganell",
          "ca": "Marganell"
        }
      },
      {
        "code": "114",
        "names": {
          "en": "Martorell",
          "es": "Martorell",
          "ca": "Martorell"
        }
      },
      {
        "code": "115",
        "names": {
          "en": "Martorelles",
          "es": "Martorelles",
          "ca": "Martorelles"
        }
      },
      {
        "code": "116",
        "names": {
          "en": "Masies de Roda, Les",
          "es": "Masies de Roda, Les",
          "ca": "Masies de Roda, Les"
        }
      },
      {
        "code": "117",
        "names": {
          "en": "Masies de Voltregà, Les",
          "es": "Masies de Voltregà, Les",
          "ca": "Masies de Voltregà, Les"
        }
      },
      {
        "code": "118",
        "names": {
          "en": "Masnou, El",
          "es": "Masnou, El",
          "ca": "Masnou, El"
        }
      },
      {
        "code": "119",
        "names": {
          "en": "Masquefa",
          "es": "Masquefa",
          "ca": "Masquefa"
        }
      },
      {
        "code": "120",
        "names": {
          "en": "Matadepera",
          "es": "Matadepera",
          "ca": "Matadepera"
        }
      },
      {
        "code": "121",
        "names": {
          "en": "Mataró",
          "es": "Mataró",
          "ca": "Mataró"
        }
      },
      {
        "code": "122",
        "names": {
          "en": "Mediona",
          "es": "Mediona",
          "ca": "Mediona"
        }
      },
      {
        "code": "138",
        "names": {
          "en": "Moià",
          "es": "Moià",
          "ca": "Moià"
        }
      },
      {
        "code": "123",
        "names": {
          "en": "Molins de Rei",
          "es": "Molins de Rei",
          "ca": "Molins de Rei"
        }
      },
      {
        "code": "124",
        "names": {
          "en": "Mollet del Vallès",
          "es": "Mollet del Vallès",
          "ca": "Mollet del Vallès"
        }
      },
      {
        "code": "128",
        "names": {
          "en": "Monistrol de Calders",
          "es": "Monistrol de Calders",
          "ca": "Monistrol de Calders"
        }
      },
      {
        "code": "127",
        "names": {
          "en": "Monistrol de Montserrat",
          "es": "Monistrol de Montserrat",
          "ca": "Monistrol de Montserrat"
        }
      },
      {
        "code": "125",
        "names": {
          "en": "Montcada i Reixac",
          "es": "Montcada i Reixac",
          "ca": "Montcada i Reixac"
        }
      },
      {
        "code": "130",
        "names": {
          "en": "Montclar",
          "es": "Montclar",
          "ca": "Montclar"
        }
      },
      {
        "code": "131",
        "names": {
          "en": "Montesquiu",
          "es": "Montesquiu",
          "ca": "Montesquiu"
        }
      },
      {
        "code": "126",
        "names": {
          "en": "Montgat",
          "es": "Montgat",
          "ca": "Montgat"
        }
      },
      {
        "code": "132",
        "names": {
          "en": "Montmajor",
          "es": "Montmajor",
          "ca": "Montmajor"
        }
      },
      {
        "code": "133",
        "names": {
          "en": "Montmaneu",
          "es": "Montmaneu",
          "ca": "Montmaneu"
        }
      },
      {
        "code": "135",
        "names": {
          "en": "Montmeló",
          "es": "Montmeló",
          "ca": "Montmeló"
        }
      },
      {
        "code": "136",
        "names": {
          "en": "Montornès del Vallès",
          "es": "Montornès del Vallès",
          "ca": "Montornès del Vallès"
        }
      },
      {
        "code": "137",
        "names": {
          "en": "Montseny",
          "es": "Montseny",
          "ca": "Montseny"
        }
      },
      {
        "code": "129",
        "names": {
          "en": "Muntanyola",
          "es": "Muntanyola",
          "ca": "Muntanyola"
        }
      },
      {
        "code": "139",
        "names": {
          "en": "Mura",
          "es": "Mura",
          "ca": "Mura"
        }
      },
      {
        "code": "140",
        "names": {
          "en": "Navarcles",
          "es": "Navarcles",
          "ca": "Navarcles"
        }
      },
      {
        "code": "141",
        "names": {
          "en": "Navàs",
          "es": "Navàs",
          "ca": "Navàs"
        }
      },
      {
        "code": "142",
        "names": {
          "en": "Nou de Berguedà, La",
          "es": "Nou de Berguedà, La",
          "ca": "Nou de Berguedà, La"
        }
      },
      {
        "code": "143",
        "names": {
          "en": "Òdena",
          "es": "Òdena",
          "ca": "Òdena"
        }
      },
      {
        "code": "145",
        "names": {
          "en": "Olèrdola",
          "es": "Olèrdola",
          "ca": "Olèrdola"
        }
      },
      {
        "code": "146",
        "names": {
          "en": "Olesa de Bonesvalls",
          "es": "Olesa de Bonesvalls",
          "ca": "Olesa de Bonesvalls"
        }
      },
      {
        "code": "147",
        "names": {
          "en": "Olesa de Montserrat",
          "es": "Olesa de Montserrat",
          "ca": "Olesa de Montserrat"
        }
      },
      {
        "code": "148",
        "names": {
          "en": "Olivella",
          "es": "Olivella",
          "ca": "Olivella"
        }
      },
      {
        "code": "149",
        "names": {
          "en": "Olost",
          "es": "Olost",
          "ca": "Olost"
        }
      },
      {
        "code": "144",
        "names": {
          "en": "Olvan",
          "es": "Olvan",
          "ca": "Olvan"
        }
      },
      {
        "code": "150",
        "names": {
          "en": "Orís",
          "es": "Orís",
          "ca": "Orís"
        }
      },
      {
        "code": "151",
        "names": {
          "en": "Oristà",
          "es": "Oristà",
          "ca": "Oristà"
        }
      },
      {
        "code": "152",
        "names": {
          "en": "Orpí",
          "es": "Orpí",
          "ca": "Orpí"
        }
      },
      {
        "code": "153",
        "names": {
          "en": "Òrrius",
          "es": "Òrrius",
          "ca": "Òrrius"
        }
      },
      {
        "code": "154",
        "names": {
          "en": "Pacs del Penedès",
          "es": "Pacs del Penedès",
          "ca": "Pacs del Penedès"
        }
      },
      {
        "code": "155",
        "names": {
          "en": "Palafolls",
          "es": "Palafolls",
          "ca": "Palafolls"
        }
      },
      {
        "code": "156",
        "names": {
          "en": "Palau-solità i Plegamans",
          "es": "Palau-solità i Plegamans",
          "ca": "Palau-solità i Plegamans"
        }
      },
      {
        "code": "157",
        "names": {
          "en": "Pallejà",
          "es": "Pallejà",
          "ca": "Pallejà"
        }
      },
      {
        "code": "905",
        "names": {
          "en": "Palma de Cervelló, La",
          "es": "Palma de Cervelló, La",
          "ca": "Palma de Cervelló, La"
        }
      },
      {
        "code": "158",
        "names": {
          "en": "Papiol, El",
          "es": "Papiol, El",
          "ca": "Papiol, El"
        }
      },
      {
        "code": "159",
        "names": {
          "en": "Parets del Vallès",
          "es": "Parets del Vallès",
          "ca": "Parets del Vallès"
        }
      },
      {
        "code": "160",
        "names": {
          "en": "Perafita",
          "es": "Perafita",
          "ca": "Perafita"
        }
      },
      {
        "code": "161",
        "names": {
          "en": "Piera",
          "es": "Piera",
          "ca": "Piera"
        }
      },
      {
        "code": "163",
        "names": {
          "en": "Pineda de Mar",
          "es": "Pineda de Mar",
          "ca": "Pineda de Mar"
        }
      },
      {
        "code": "164",
        "names": {
          "en": "Pla del Penedès, El",
          "es": "Pla del Penedès, El",
          "ca": "Pla del Penedès, El"
        }
      },
      {
        "code": "165",
        "names": {
          "en": "Pobla de Claramunt, La",
          "es": "Pobla de Claramunt, La",
          "ca": "Pobla de Claramunt, La"
        }
      },
      {
        "code": "166",
        "names": {
          "en": "Pobla de Lillet, La",
          "es": "Pobla de Lillet, La",
          "ca": "Pobla de Lillet, La"
        }
      },
      {
        "code": "167",
        "names": {
          "en": "Polinyà",
          "es": "Polinyà",
          "ca": "Polinyà"
        }
      },
      {
        "code": "182",
        "names": {
          "en": "Pont de Vilomara i Rocafort, El",
          "es": "Pont de Vilomara i Rocafort, El",
          "ca": "Pont de Vilomara i Rocafort, El"
        }
      },
      {
        "code": "168",
        "names": {
          "en": "Pontons",
          "es": "Pontons",
          "ca": "Pontons"
        }
      },
      {
        "code": "169",
        "names": {
          "en": "Prat de Llobregat, El",
          "es": "Prat de Llobregat, El",
          "ca": "Prat de Llobregat, El"
        }
      },
      {
        "code": "171",
        "names": {
          "en": "Prats de Lluçanès",
          "es": "Prats de Lluçanès",
          "ca": "Prats de Lluçanès"
        }
      },
      {
        "code": "170",
        "names": {
          "en": "Prats de Rei, Els",
          "es": "Prats de Rei, Els",
          "ca": "Prats de Rei, Els"
        }
      },
      {
        "code": "230",
        "names": {
          "en": "Premià de Dalt",
          "es": "Premià de Dalt",
          "ca": "Premià de Dalt"
        }
      },
      {
        "code": "172",
        "names": {
          "en": "Premià de Mar",
          "es": "Premià de Mar",
          "ca": "Premià de Mar"
        }
      },
      {
        "code": "174",
        "names": {
          "en": "Puigdàlber",
          "es": "Puigdàlber",
          "ca": "Puigdàlber"
        }
      },
      {
        "code": "175",
        "names": {
          "en": "Puig-reig",
          "es": "Puig-reig",
          "ca": "Puig-reig"
        }
      },
      {
        "code": "176",
        "names": {
          "en": "Pujalt",
          "es": "Pujalt",
          "ca": "Pujalt"
        }
      },
      {
        "code": "177",
        "names": {
          "en": "Quar, La",
          "es": "Quar, La",
          "ca": "Quar, La"
        }
      },
      {
        "code": "178",
        "names": {
          "en": "Rajadell",
          "es": "Rajadell",
          "ca": "Rajadell"
        }
      },
      {
        "code": "179",
        "names": {
          "en": "Rellinars",
          "es": "Rellinars",
          "ca": "Rellinars"
        }
      },
      {
        "code": "180",
        "names": {
          "en": "Ripollet",
          "es": "Ripollet",
          "ca": "Ripollet"
        }
      },
      {
        "code": "181",
        "names": {
          "en": "Roca del Vallès, La",
          "es": "Roca del Vallès, La",
          "ca": "Roca del Vallès, La"
        }
      },
      {
        "code": "183",
        "names": {
          "en": "Roda de Ter",
          "es": "Roda de Ter",
          "ca": "Roda de Ter"
        }
      },
      {
        "code": "184",
        "names": {
          "en": "Rubí",
          "es": "Rubí",
          "ca": "Rubí"
        }
      },
      {
        "code": "185",
        "names": {
          "en": "Rubió",
          "es": "Rubió",
          "ca": "Rubió"
        }
      },
      {
        "code": "901",
        "names": {
          "en": "Rupit i Pruit",
          "es": "Rupit i Pruit",
          "ca": "Rupit i Pruit"
        }
      },
      {
        "code": "187",
        "names": {
          "en": "Sabadell",
          "es": "Sabadell",
          "ca": "Sabadell"
        }
      },
      {
        "code": "188",
        "names": {
          "en": "Sagàs",
          "es": "Sagàs",
          "ca": "Sagàs"
        }
      },
      {
        "code": "190",
        "names": {
          "en": "Saldes",
          "es": "Saldes",
          "ca": "Saldes"
        }
      },
      {
        "code": "191",
        "names": {
          "en": "Sallent",
          "es": "Sallent",
          "ca": "Sallent"
        }
      },
      {
        "code": "194",
        "names": {
          "en": "Sant Adrià de Besòs",
          "es": "Sant Adrià de Besòs",
          "ca": "Sant Adrià de Besòs"
        }
      },
      {
        "code": "195",
        "names": {
          "en": "Sant Agustí de Lluçanès",
          "es": "Sant Agustí de Lluçanès",
          "ca": "Sant Agustí de Lluçanès"
        }
      },
      {
        "code": "196",
        "names": {
          "en": "Sant Andreu de la Barca",
          "es": "Sant Andreu de la Barca",
          "ca": "Sant Andreu de la Barca"
        }
      },
      {
        "code": "197",
        "names": {
          "en": "Sant Andreu de Llavaneres",
          "es": "Sant Andreu de Llavaneres",
          "ca": "Sant Andreu de Llavaneres"
        }
      },
      {
        "code": "198",
        "names": {
          "en": "Sant Antoni de Vilamajor",
          "es": "Sant Antoni de Vilamajor",
          "ca": "Sant Antoni de Vilamajor"
        }
      },
      {
        "code": "199",
        "names": {
          "en": "Sant Bartomeu del Grau",
          "es": "Sant Bartomeu del Grau",
          "ca": "Sant Bartomeu del Grau"
        }
      },
      {
        "code": "200",
        "names": {
          "en": "Sant Boi de Llobregat",
          "es": "Sant Boi de Llobregat",
          "ca": "Sant Boi de Llobregat"
        }
      },
      {
        "code": "201",
        "names": {
          "en": "Sant Boi de Lluçanès",
          "es": "Sant Boi de Lluçanès",
          "ca": "Sant Boi de Lluçanès"
        }
      },
      {
        "code": "203",
        "names": {
          "en": "Sant Cebrià de Vallalta",
          "es": "Sant Cebrià de Vallalta",
          "ca": "Sant Cebrià de Vallalta"
        }
      },
      {
        "code": "202",
        "names": {
          "en": "Sant Celoni",
          "es": "Sant Celoni",
          "ca": "Sant Celoni"
        }
      },
      {
        "code": "204",
        "names": {
          "en": "Sant Climent de Llobregat",
          "es": "Sant Climent de Llobregat",
          "ca": "Sant Climent de Llobregat"
        }
      },
      {
        "code": "205",
        "names": {
          "en": "Sant Cugat del Vallès",
          "es": "Sant Cugat del Vallès",
          "ca": "Sant Cugat del Vallès"
        }
      },
      {
        "code": "206",
        "names": {
          "en": "Sant Cugat Sesgarrigues",
          "es": "Sant Cugat Sesgarrigues",
          "ca": "Sant Cugat Sesgarrigues"
        }
      },
      {
        "code": "207",
        "names": {
          "en": "Sant Esteve de Palautordera",
          "es": "Sant Esteve de Palautordera",
          "ca": "Sant Esteve de Palautordera"
        }
      },
      {
        "code": "208",
        "names": {
          "en": "Sant Esteve Sesrovires",
          "es": "Sant Esteve Sesrovires",
          "ca": "Sant Esteve Sesrovires"
        }
      },
      {
        "code": "210",
        "names": {
          "en": "Sant Feliu de Codines",
          "es": "Sant Feliu de Codines",
          "ca": "Sant Feliu de Codines"
        }
      },
      {
        "code": "211",
        "names": {
          "en": "Sant Feliu de Llobregat",
          "es": "Sant Feliu de Llobregat",
          "ca": "Sant Feliu de Llobregat"
        }
      },
      {
        "code": "212",
        "names": {
          "en": "Sant Feliu Sasserra",
          "es": "Sant Feliu Sasserra",
          "ca": "Sant Feliu Sasserra"
        }
      },
      {
        "code": "209",
        "names": {
          "en": "Sant Fost de Campsentelles",
          "es": "Sant Fost de Campsentelles",
          "ca": "Sant Fost de Campsentelles"
        }
      },
      {
        "code": "213",
        "names": {
          "en": "Sant Fruitós de Bages",
          "es": "Sant Fruitós de Bages",
          "ca": "Sant Fruitós de Bages"
        }
      },
      {
        "code": "215",
        "names": {
          "en": "Sant Hipòlit de Voltregà",
          "es": "Sant Hipòlit de Voltregà",
          "ca": "Sant Hipòlit de Voltregà"
        }
      },
      {
        "code": "193",
        "names": {
          "en": "Sant Iscle de Vallalta",
          "es": "Sant Iscle de Vallalta",
          "ca": "Sant Iscle de Vallalta"
        }
      },
      {
        "code": "216",
        "names": {
          "en": "Sant Jaume de Frontanyà",
          "es": "Sant Jaume de Frontanyà",
          "ca": "Sant Jaume de Frontanyà"
        }
      },
      {
        "code": "218",
        "names": {
          "en": "Sant Joan de Vilatorrada",
          "es": "Sant Joan de Vilatorrada",
          "ca": "Sant Joan de Vilatorrada"
        }
      },
      {
        "code": "217",
        "names": {
          "en": "Sant Joan Despí",
          "es": "Sant Joan Despí",
          "ca": "Sant Joan Despí"
        }
      },
      {
        "code": "903",
        "names": {
          "en": "Sant Julià de Cerdanyola",
          "es": "Sant Julià de Cerdanyola",
          "ca": "Sant Julià de Cerdanyola"
        }
      },
      {
        "code": "220",
        "names": {
          "en": "Sant Julià de Vilatorta",
          "es": "Sant Julià de Vilatorta",
          "ca": "Sant Julià de Vilatorta"
        }
      },
      {
        "code": "221",
        "names": {
          "en": "Sant Just Desvern",
          "es": "Sant Just Desvern",
          "ca": "Sant Just Desvern"
        }
      },
      {
        "code": "222",
        "names": {
          "en": "Sant Llorenç d'Hortons",
          "es": "Sant Llorenç d'Hortons",
          "ca": "Sant Llorenç d'Hortons"
        }
      },
      {
        "code": "223",
        "names": {
          "en": "Sant Llorenç Savall",
          "es": "Sant Llorenç Savall",
          "ca": "Sant Llorenç Savall"
        }
      },
      {
        "code": "225",
        "names": {
          "en": "Sant Martí d'Albars",
          "es": "Sant Martí d'Albars",
          "ca": "Sant Martí d'Albars"
        }
      },
      {
        "code": "224",
        "names": {
          "en": "Sant Martí de Centelles",
          "es": "Sant Martí de Centelles",
          "ca": "Sant Martí de Centelles"
        }
      },
      {
        "code": "226",
        "names": {
          "en": "Sant Martí de Tous",
          "es": "Sant Martí de Tous",
          "ca": "Sant Martí de Tous"
        }
      },
      {
        "code": "227",
        "names": {
          "en": "Sant Martí Sarroca",
          "es": "Sant Martí Sarroca",
          "ca": "Sant Martí Sarroca"
        }
      },
      {
        "code": "228",
        "names": {
          "en": "Sant Martí Sesgueioles",
          "es": "Sant Martí Sesgueioles",
          "ca": "Sant Martí Sesgueioles"
        }
      },
      {
        "code": "229",
        "names": {
          "en": "Sant Mateu de Bages",
          "es": "Sant Mateu de Bages",
          "ca": "Sant Mateu de Bages"
        }
      },
      {
        "code": "231",
        "names": {
          "en": "Sant Pere de Ribes",
          "es": "Sant Pere de Ribes",
          "ca": "Sant Pere de Ribes"
        }
      },
      {
        "code": "232",
        "names": {
          "en": "Sant Pere de Riudebitlles",
          "es": "Sant Pere de Riudebitlles",
          "ca": "Sant Pere de Riudebitlles"
        }
      },
      {
        "code": "233",
        "names": {
          "en": "Sant Pere de Torelló",
          "es": "Sant Pere de Torelló",
          "ca": "Sant Pere de Torelló"
        }
      },
      {
        "code": "234",
        "names": {
          "en": "Sant Pere de Vilamajor",
          "es": "Sant Pere de Vilamajor",
          "ca": "Sant Pere de Vilamajor"
        }
      },
      {
        "code": "189",
        "names": {
          "en": "Sant Pere Sallavinera",
          "es": "Sant Pere Sallavinera",
          "ca": "Sant Pere Sallavinera"
        }
      },
      {
        "code": "235",
        "names": {
          "en": "Sant Pol de Mar",
          "es": "Sant Pol de Mar",
          "ca": "Sant Pol de Mar"
        }
      },
      {
        "code": "236",
        "names": {
          "en": "Sant Quintí de Mediona",
          "es": "Sant Quintí de Mediona",
          "ca": "Sant Quintí de Mediona"
        }
      },
      {
        "code": "237",
        "names": {
          "en": "Sant Quirze de Besora",
          "es": "Sant Quirze de Besora",
          "ca": "Sant Quirze de Besora"
        }
      },
      {
        "code": "238",
        "names": {
          "en": "Sant Quirze del Vallès",
          "es": "Sant Quirze del Vallès",
          "ca": "Sant Quirze del Vallès"
        }
      },
      {
        "code": "239",
        "names": {
          "en": "Sant Quirze Safaja",
          "es": "Sant Quirze Safaja",
          "ca": "Sant Quirze Safaja"
        }
      },
      {
        "code": "240",
        "names": {
          "en": "Sant Sadurní d'Anoia",
          "es": "Sant Sadurní d'Anoia",
          "ca": "Sant Sadurní d'Anoia"
        }
      },
      {
        "code": "241",
        "names": {
          "en": "Sant Sadurní d'Osormort",
          "es": "Sant Sadurní d'Osormort",
          "ca": "Sant Sadurní d'Osormort"
        }
      },
      {
        "code": "098",
        "names": {
          "en": "Sant Salvador de Guardiola",
          "es": "Sant Salvador de Guardiola",
          "ca": "Sant Salvador de Guardiola"
        }
      },
      {
        "code": "262",
        "names": {
          "en": "Sant Vicenç de Castellet",
          "es": "Sant Vicenç de Castellet",
          "ca": "Sant Vicenç de Castellet"
        }
      },
      {
        "code": "264",
        "names": {
          "en": "Sant Vicenç de Montalt",
          "es": "Sant Vicenç de Montalt",
          "ca": "Sant Vicenç de Montalt"
        }
      },
      {
        "code": "265",
        "names": {
          "en": "Sant Vicenç de Torelló",
          "es": "Sant Vicenç de Torelló",
          "ca": "Sant Vicenç de Torelló"
        }
      },
      {
        "code": "263",
        "names": {
          "en": "Sant Vicenç dels Horts",
          "es": "Sant Vicenç dels Horts",
          "ca": "Sant Vicenç dels Horts"
        }
      },
      {
        "code": "243",
        "names": {
          "en": "Santa Cecília de Voltregà",
          "es": "Santa Cecília de Voltregà",
          "ca": "Santa Cecília de Voltregà"
        }
      },
      {
        "code": "244",
        "names": {
          "en": "Santa Coloma de Cervelló",
          "es": "Santa Coloma de Cervelló",
          "ca": "Santa Coloma de Cervelló"
        }
      },
      {
        "code": "245",
        "names": {
          "en": "Santa Coloma de Gramenet",
          "es": "Santa Coloma de Gramenet",
          "ca": "Santa Coloma de Gramenet"
        }
      },
      {
        "code": "246",
        "names": {
          "en": "Santa Eugènia de Berga",
          "es": "Santa Eugènia de Berga",
          "ca": "Santa Eugènia de Berga"
        }
      },
      {
        "code": "247",
        "names": {
          "en": "Santa Eulàlia de Riuprimer",
          "es": "Santa Eulàlia de Riuprimer",
          "ca": "Santa Eulàlia de Riuprimer"
        }
      },
      {
        "code": "248",
        "names": {
          "en": "Santa Eulàlia de Ronçana",
          "es": "Santa Eulàlia de Ronçana",
          "ca": "Santa Eulàlia de Ronçana"
        }
      },
      {
        "code": "249",
        "names": {
          "en": "Santa Fe del Penedès",
          "es": "Santa Fe del Penedès",
          "ca": "Santa Fe del Penedès"
        }
      },
      {
        "code": "250",
        "names": {
          "en": "Santa Margarida de Montbui",
          "es": "Santa Margarida de Montbui",
          "ca": "Santa Margarida de Montbui"
        }
      },
      {
        "code": "251",
        "names": {
          "en": "Santa Margarida i els Monjos",
          "es": "Santa Margarida i els Monjos",
          "ca": "Santa Margarida i els Monjos"
        }
      },
      {
        "code": "253",
        "names": {
          "en": "Santa Maria de Besora",
          "es": "Santa Maria de Besora",
          "ca": "Santa Maria de Besora"
        }
      },
      {
        "code": "256",
        "names": {
          "en": "Santa Maria de Martorelles",
          "es": "Santa Maria de Martorelles",
          "ca": "Santa Maria de Martorelles"
        }
      },
      {
        "code": "255",
        "names": {
          "en": "Santa Maria de Merlès",
          "es": "Santa Maria de Merlès",
          "ca": "Santa Maria de Merlès"
        }
      },
      {
        "code": "257",
        "names": {
          "en": "Santa Maria de Miralles",
          "es": "Santa Maria de Miralles",
          "ca": "Santa Maria de Miralles"
        }
      },
      {
        "code": "259",
        "names": {
          "en": "Santa Maria de Palautordera",
          "es": "Santa Maria de Palautordera",
          "ca": "Santa Maria de Palautordera"
        }
      },
      {
        "code": "258",
        "names": {
          "en": "Santa Maria d'Oló",
          "es": "Santa Maria d'Oló",
          "ca": "Santa Maria d'Oló"
        }
      },
      {
        "code": "260",
        "names": {
          "en": "Santa Perpètua de Mogoda",
          "es": "Santa Perpètua de Mogoda",
          "ca": "Santa Perpètua de Mogoda"
        }
      },
      {
        "code": "261",
        "names": {
          "en": "Santa Susanna",
          "es": "Santa Susanna",
          "ca": "Santa Susanna"
        }
      },
      {
        "code": "192",
        "names": {
          "en": "Santpedor",
          "es": "Santpedor",
          "ca": "Santpedor"
        }
      },
      {
        "code": "267",
        "names": {
          "en": "Sentmenat",
          "es": "Sentmenat",
          "ca": "Sentmenat"
        }
      },
      {
        "code": "269",
        "names": {
          "en": "Seva",
          "es": "Seva",
          "ca": "Seva"
        }
      },
      {
        "code": "270",
        "names": {
          "en": "Sitges",
          "es": "Sitges",
          "ca": "Sitges"
        }
      },
      {
        "code": "271",
        "names": {
          "en": "Sobremunt",
          "es": "Sobremunt",
          "ca": "Sobremunt"
        }
      },
      {
        "code": "272",
        "names": {
          "en": "Sora",
          "es": "Sora",
          "ca": "Sora"
        }
      },
      {
        "code": "273",
        "names": {
          "en": "Subirats",
          "es": "Subirats",
          "ca": "Subirats"
        }
      },
      {
        "code": "274",
        "names": {
          "en": "Súria",
          "es": "Súria",
          "ca": "Súria"
        }
      },
      {
        "code": "276",
        "names": {
          "en": "Tagamanent",
          "es": "Tagamanent",
          "ca": "Tagamanent"
        }
      },
      {
        "code": "277",
        "names": {
          "en": "Talamanca",
          "es": "Talamanca",
          "ca": "Talamanca"
        }
      },
      {
        "code": "278",
        "names": {
          "en": "Taradell",
          "es": "Taradell",
          "ca": "Taradell"
        }
      },
      {
        "code": "275",
        "names": {
          "en": "Tavèrnoles",
          "es": "Tavèrnoles",
          "ca": "Tavèrnoles"
        }
      },
      {
        "code": "280",
        "names": {
          "en": "Tavertet",
          "es": "Tavertet",
          "ca": "Tavertet"
        }
      },
      {
        "code": "281",
        "names": {
          "en": "Teià",
          "es": "Teià",
          "ca": "Teià"
        }
      },
      {
        "code": "279",
        "names": {
          "en": "Terrassa",
          "es": "Terrassa",
          "ca": "Terrassa"
        }
      },
      {
        "code": "282",
        "names": {
          "en": "Tiana",
          "es": "Tiana",
          "ca": "Tiana"
        }
      },
      {
        "code": "283",
        "names": {
          "en": "Tona",
          "es": "Tona",
          "ca": "Tona"
        }
      },
      {
        "code": "284",
        "names": {
          "en": "Tordera",
          "es": "Tordera",
          "ca": "Tordera"
        }
      },
      {
        "code": "285",
        "names": {
          "en": "Torelló",
          "es": "Torelló",
          "ca": "Torelló"
        }
      },
      {
        "code": "286",
        "names": {
          "en": "Torre de Claramunt, La",
          "es": "Torre de Claramunt, La",
          "ca": "Torre de Claramunt, La"
        }
      },
      {
        "code": "287",
        "names": {
          "en": "Torrelavit",
          "es": "Torrelavit",
          "ca": "Torrelavit"
        }
      },
      {
        "code": "288",
        "names": {
          "en": "Torrelles de Foix",
          "es": "Torrelles de Foix",
          "ca": "Torrelles de Foix"
        }
      },
      {
        "code": "289",
        "names": {
          "en": "Torrelles de Llobregat",
          "es": "Torrelles de Llobregat",
          "ca": "Torrelles de Llobregat"
        }
      },
      {
        "code": "290",
        "names": {
          "en": "Ullastrell",
          "es": "Ullastrell",
          "ca": "Ullastrell"
        }
      },
      {
        "code": "291",
        "names": {
          "en": "Vacarisses",
          "es": "Vacarisses",
          "ca": "Vacarisses"
        }
      },
      {
        "code": "292",
        "names": {
          "en": "Vallbona d'Anoia",
          "es": "Vallbona d'Anoia",
          "ca": "Vallbona d'Anoia"
        }
      },
      {
        "code": "293",
        "names": {
          "en": "Vallcebre",
          "es": "Vallcebre",
          "ca": "Vallcebre"
        }
      },
      {
        "code": "294",
        "names": {
          "en": "Vallgorguina",
          "es": "Vallgorguina",
          "ca": "Vallgorguina"
        }
      },
      {
        "code": "295",
        "names": {
          "en": "Vallirana",
          "es": "Vallirana",
          "ca": "Vallirana"
        }
      },
      {
        "code": "296",
        "names": {
          "en": "Vallromanes",
          "es": "Vallromanes",
          "ca": "Vallromanes"
        }
      },
      {
        "code": "297",
        "names": {
          "en": "Veciana",
          "es": "Veciana",
          "ca": "Veciana"
        }
      },
      {
        "code": "298",
        "names": {
          "en": "Vic",
          "es": "Vic",
          "ca": "Vic"
        }
      },
      {
        "code": "299",
        "names": {
          "en": "Vilada",
          "es": "Vilada",
          "ca": "Vilada"
        }
      },
      {
        "code": "301",
        "names": {
          "en": "Viladecans",
          "es": "Viladecans",
          "ca": "Viladecans"
        }
      },
      {
        "code": "300",
        "names": {
          "en": "Viladecavalls",
          "es": "Viladecavalls",
          "ca": "Viladecavalls"
        }
      },
      {
        "code": "305",
        "names": {
          "en": "Vilafranca del Penedès",
          "es": "Vilafranca del Penedès",
          "ca": "Vilafranca del Penedès"
        }
      },
      {
        "code": "306",
        "names": {
          "en": "Vilalba Sasserra",
          "es": "Vilalba Sasserra",
          "ca": "Vilalba Sasserra"
        }
      },
      {
        "code": "303",
        "names": {
          "en": "Vilanova de Sau",
          "es": "Vilanova de Sau",
          "ca": "Vilanova de Sau"
        }
      },
      {
        "code": "302",
        "names": {
          "en": "Vilanova del Camí",
          "es": "Vilanova del Camí",
          "ca": "Vilanova del Camí"
        }
      },
      {
        "code": "902",
        "names": {
          "en": "Vilanova del Vallès",
          "es": "Vilanova del Vallès",
          "ca": "Vilanova del Vallès"
        }
      },
      {
        "code": "307",
        "names": {
          "en": "Vilanova i la Geltrú",
          "es": "Vilanova i la Geltrú",
          "ca": "Vilanova i la Geltrú"
        }
      },
      {
        "code": "214",
        "names": {
          "en": "Vilassar de Dalt",
          "es": "Vilassar de Dalt",
          "ca": "Vilassar de Dalt"
        }
      },
      {
        "code": "219",
        "names": {
          "en": "Vilassar de Mar",
          "es": "Vilassar de Mar",
          "ca": "Vilassar de Mar"
        }
      },
      {
        "code": "304",
        "names": {
          "en": "Vilobí del Penedès",
          "es": "Vilobí del Penedès",
          "ca": "Vilobí del Penedès"
        }
      },
      {
        "code": "308",
        "names": {
          "en": "Viver i Serrateix",
          "es": "Viver i Serrateix",
          "ca": "Viver i Serrateix"
        }
      }
    ],
    "shelters": [
      {
        "id": "9",
        "name": "La Sala",
        "address": "C. Major, 14 08256 Rajadell",
        "latitude": 41.72758033,
        "longitude": 1.70593518,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "13",
        "name": "Biblioteca El Clot - Josep Benet",
        "address": "Pl. de les Glòries Catalanes, 37-38",
        "latitude": 41.40260093,
        "longitude": 2.18805029,
        "openHours": "Juliol i Setembre: dt., dc. i dv. 09:30 - 13:30 i 15:30 - 20:00 | dl i dj. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "15",
        "name": "CUESB",
        "address": "Llacuna, 25",
        "latitude": 41.39898264,
        "longitude": 2.20143849,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "16",
        "name": "Parc de la Sagrada Família",
        "address": "Pl. Sagrada Família, 1",
        "latitude": 41.40479488,
        "longitude": 2.17247136,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "17",
        "name": "Plaça de la Farga",
        "address": "Pl. Farga, 1",
        "latitude": 41.3723405,
        "longitude": 2.1385867,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "22",
        "name": "Escola Mercè Rodoreda",
        "address": "C. del Vesuvi, 35",
        "latitude": 41.44590735,
        "longitude": 2.18557896,
        "openHours": "Juliol: dl. a dv. 17:30 - 20:30 | ds. 11:00 - 14:00 | dg. 11:00 - 14:00 || Agost: dl. a dv. 17:30 - 20:30 | ds. 17:30 - 20:30 | dg. 17:30 - 20:30 || Setembre: Tancat",
        "hasWater": true
      },
      {
        "id": "23",
        "name": "Zones d'ombra passeig marítim",
        "address": "Pg. Marítim de Canet de Mar, s/n",
        "latitude": 41.58750669,
        "longitude": 2.58477282,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "25",
        "name": "Centre cívic Cabot i Barba",
        "address": "Pl. Miquel Biada, 5",
        "latitude": 41.53365018,
        "longitude": 2.44498965,
        "openHours": "09:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "27",
        "name": "Biblioteca de la Serra",
        "address": "Pl. de Cristóbal Ramos, 1",
        "latitude": 41.54961554,
        "longitude": 2.12888061,
        "openHours": "09:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "28",
        "name": "Parc de Diagonal Mar",
        "address": "C. de Llull, 356 - 360",
        "latitude": 41.40850157,
        "longitude": 2.21338281,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "30",
        "name": "Piscines del Centre Esportiu Municipal Trinitat Vella",
        "address": "Via Bàrcino, 84-86",
        "latitude": 41.451447,
        "longitude": 2.1931049,
        "openHours": "Juliol i Agost: dl. a dv. 10:00 - 19:30 | ds. 10:00 - 19:30 | dg. 10:00 - 19:30 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "31",
        "name": "Casal d'avis",
        "address": "C. Pintor Vila Puig, 22",
        "latitude": 41.53373289,
        "longitude": 2.07998521,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "32",
        "name": "Casal de la Gent Gran",
        "address": "Ctra Terrassa, 35",
        "latitude": 41.59741942,
        "longitude": 2.02643738,
        "openHours": "08:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "33",
        "name": "Casal Cívic i Comunitari l'Hospitalet de Llobregat  - Bellvitge",
        "address": "Av. d'Amèrica, 61-67",
        "latitude": 41.3511437,
        "longitude": 2.1084879,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "35",
        "name": "Parròquia del Crist Rei",
        "address": "C. Martí Molins, 45",
        "latitude": 41.42353944,
        "longitude": 2.18775719,
        "openHours": "dl. a dv. 10:00 - 13:00 i 18:00 - 20:30 | ds. 10:00 - 13:00 i 18:00 - 20:30 | dg. 10:00 - 13:00",
        "hasWater": false
      },
      {
        "id": "37",
        "name": "CEM Cotxeres Borbó",
        "address": "Pl. de Carmen Laforet, 7",
        "latitude": 41.42669639,
        "longitude": 2.17685337,
        "openHours": "NA | ds. 08:00 - 20:00 | dg. 09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "38",
        "name": "Centre cívic Convent Sant Agustí",
        "address": "C. del Comerç, 36",
        "latitude": 41.38742762,
        "longitude": 2.18169453,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 22:00 | ds. 10:00 - 14:00 i 16:00 - 21:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "41",
        "name": "Casal Cívic i Comunitari Canovelles - veïnat Pau Casals",
        "address": "Pl. de Pau Casals, s/n",
        "latitude": 41.6167578,
        "longitude": 2.274642,
        "openHours": "dl. a dv. 09:00 - 22:00:00",
        "hasWater": true
      },
      {
        "id": "43",
        "name": "Casa del Marquès",
        "address": "Pg. del Bellresguard, 12",
        "latitude": 41.47807183,
        "longitude": 2.30445872,
        "openHours": "dl. a dj. 08:00 -  20:00 | dv. 08:00 - 15:30",
        "hasWater": true
      },
      {
        "id": "45",
        "name": "Parc Fondo d'en Peixo",
        "address": "Parc Fondo d'en Peixo",
        "latitude": 41.32818899,
        "longitude": 2.09064599,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "46",
        "name": "Biblioteca Sant Gervasi - Joan Maragall",
        "address": "Sant Gervasi de Cassoles, 85",
        "latitude": 41.40595538,
        "longitude": 2.13599293,
        "openHours": "dl., dc. i dv. 09:30 - 13:30 i 15:30 - 20:30 | dt. i dj. 09:30 - 20:30 | Sala d'estudi: dl. a dj. 20:30 - 00:00 | ds. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "50",
        "name": "Casal de gent gran Parc del Clot",
        "address": "Pl. Joan Casanelles, 1",
        "latitude": 41.40854187,
        "longitude": 2.19170324,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:30 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "51",
        "name": "Ajuntament de Vallirana",
        "address": "C. Major 329, Vallirana, Barcelona",
        "latitude": 41.38811122,
        "longitude": 1.93203515,
        "openHours": "dl. a dv. 08:30 - 14:30",
        "hasWater": true
      },
      {
        "id": "53",
        "name": "Piscines municipals Sant Feliu Sasserra",
        "address": "Zona esportiva Sant Roc",
        "latitude": 41.94430608,
        "longitude": 2.0154441,
        "openHours": "10:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "54",
        "name": "Mercat municipal",
        "address": "Pl. mercat, s/n",
        "latitude": 41.6163319,
        "longitude": 2.08767706,
        "openHours": "09:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "57",
        "name": "Casal de la gent gran",
        "address": "Av. Rei en Jaume, 55",
        "latitude": 41.6371375,
        "longitude": 2.35544466,
        "openHours": "dl. a dv. 09:30 - 13:30 || Tancat de l’11 al 27 d’agost",
        "hasWater": false
      },
      {
        "id": "58",
        "name": "Mercat de Ninot",
        "address": "C. Mallorca, 133",
        "latitude": 41.38782488,
        "longitude": 2.1544001,
        "openHours": "Juliol i Setembre: dl. a dv. 08:00 - 21:00 | ds. 08:00 - 21:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "59",
        "name": "Biblioteca de Can Peixauet",
        "address": "Av. de la Generalitat, 98, 08923 Santa Coloma de Gramenet, Barcelona",
        "latitude": 41.44413551,
        "longitude": 2.21025517,
        "openHours": "10:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "60",
        "name": "Parc Santa Anna",
        "address": "Parc Santa Anna",
        "latitude": 41.92022549,
        "longitude": 2.25821225,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "62",
        "name": "Casal d'avis Casa Nostra",
        "address": "C. Dr. Trueta, 10",
        "latitude": 41.47674843,
        "longitude": 1.61136295,
        "openHours": "10:00 - 14:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "63",
        "name": "Plaça Francesc Moragas",
        "address": "Pl. Francesc Moragas",
        "latitude": 41.92318675,
        "longitude": 2.25558545,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "64",
        "name": "Local entitats",
        "address": "Ctra. de Solsona C26, Km 136",
        "latitude": 42.0541426,
        "longitude": 1.76793475,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "65",
        "name": "Centre cívic Trinitat Vella",
        "address": "C. Foradada, 36",
        "latitude": 41.4516064,
        "longitude": 2.19117845,
        "openHours": "Juliol: dl. a dv. 08:00 - 21:00 | ds. 10:00 - 14:00 i 16:00 - 19:00 || Agost: Tancat || Setembre: dl. a dv. 08:00 - 21:00 | ds. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "66",
        "name": "CCC Olesa de Montserrat",
        "address": "Ctra. de la Puda, 08640 Olesa de Montserrat, Barcelona",
        "latitude": 41.54973906,
        "longitude": 1.88368974,
        "openHours": "dl. a dv. 15:00 - 21:00 ||  Del 22 al 31 de juliol (puntual): 09:00 - 15:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "67",
        "name": "Centre d'Art Metropolità Tecla Sala",
        "address": "Av. Josep Tarradellas, 44",
        "latitude": 41.36723024,
        "longitude": 2.11600486,
        "openHours": "11:00 - 14:00 i 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "68",
        "name": "Centre cívic - Can Taiò",
        "address": "Parc de Catalunya, s/n, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.52877781,
        "longitude": 2.18001935,
        "openHours": "dl. a dv. 15:00 - 22:00 || Juliol: dl. a dj. 15:00 - 22:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "69",
        "name": "Jardins del Dr.Pla i Armengol",
        "address": "Av. Mare de Déu de Montserrat, 132",
        "latitude": 41.41553088,
        "longitude": 2.17067228,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": false
      },
      {
        "id": "70",
        "name": "Centre Esportiu Fondo d'en Peixo",
        "address": "C. Doctor Soler i Torrens, 47",
        "latitude": 41.33025012,
        "longitude": 2.09022441,
        "openHours": "dl. a dv. 07:15 - 22:30 | ds. 08:00- 20:00 | dg. 08:00 - 14:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "71",
        "name": "Centre Desenvolupament Econòmic",
        "address": "C. de les Moreres, 48",
        "latitude": 41.33007744,
        "longitude": 2.10378073,
        "openHours": "dl. a dv. 07:15 - 21:00 || Agost: dl. a dv. 07:15 - 15:00",
        "hasWater": true
      },
      {
        "id": "72",
        "name": "Biblioteca Vapor Vell",
        "address": "Ptge. Vapor Vell, s/n",
        "latitude": 41.37692842,
        "longitude": 2.13475202,
        "openHours": "dl., dc. i dj. 09:30 - 13:30 i 15:30 - 20:30 | dt. i dv. 09:30 - 20:30 | Sala d'estudi: dl. a dj. 20:30 - 00:00 | ds. 10:00 - 14:00 | Sala d'estudi: 16:00 - 20:00 | dg. Sala d'estudi: 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "74",
        "name": "Sala de plens ajuntament de Premia de Dalt",
        "address": "Pl. de la fàbrica, 1",
        "latitude": 41.50565304,
        "longitude": 2.34562338,
        "openHours": "dl. a dv. 08:30 - 13:15",
        "hasWater": true
      },
      {
        "id": "76",
        "name": "CEM Piscines Picornell",
        "address": "Av. de l'Estadi, 30",
        "latitude": 41.36600595,
        "longitude": 2.15108599,
        "openHours": "dl. a dv. 06:45 - 00:00 | ds. 07:00 - 21:00 | dg. 07:30 - 19:00",
        "hasWater": true
      },
      {
        "id": "77",
        "name": "Casal de la gent gran",
        "address": "C. Canigó, 17",
        "latitude": 41.68019658,
        "longitude": 2.05861125,
        "openHours": "16:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "78",
        "name": "Espai jove La Nau",
        "address": "C. Baltà de Cela, 45",
        "latitude": 41.35518846,
        "longitude": 1.70352026,
        "openHours": "10:00 - 15:30 i 17:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "81",
        "name": "Centre cívic Matas i Ramis",
        "address": "Feliu i Codina, 20",
        "latitude": 41.43278971,
        "longitude": 2.1607239,
        "openHours": "Juliol i Setembre: dl. a dv. 08:30 - 22:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "82",
        "name": "L'Escorxador",
        "address": "Av. Sitges, 12, 08859 Begues",
        "latitude": 41.33106509,
        "longitude": 1.91861128,
        "openHours": "Agost: dl. a dv. 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "83",
        "name": "Castell de Torre Baró",
        "address": "Ctra. Alta de les Roquetes, 309",
        "latitude": 41.45133632,
        "longitude": 2.17629509,
        "openHours": "Juliol i Setembre: dt. a dj. 10:00 - 13:00 | dv. 10:00 - 13:00 i 17:00 - 20:00 | ds. 10:00 - 20:00 | dg. 10:00 - 14:00 || Agost: dt. a dj. 10:00 - 13:00 | dv. 10:00 - 13:00 i 17:00 - 20:00 | ds. 10:00 - 20:00 | dg. 10:00 - 14:00 | Tancat la segona i tercera setmana",
        "hasWater": false
      },
      {
        "id": "87",
        "name": "Biblioteca Campus UPC",
        "address": "Pl. del Campus, 1",
        "latitude": 41.56376555,
        "longitude": 2.02151345,
        "openHours": "Juliol: 08:30 - 14:00 || Agost tancat || Setembre: 08:30 - 20:30",
        "hasWater": false
      },
      {
        "id": "88",
        "name": "Piscines del Centre Esportiu Municipal Parc de la Ciutadella",
        "address": "Pg. de Circumval·lació, 1",
        "latitude": 41.38552854,
        "longitude": 2.18641325,
        "openHours": "dl. a dv. 07:00 - 22:30 | ds. 08:00 - 20:00 | dg. 08:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "90",
        "name": "Centre cívic Selves i Carner",
        "address": "C. Bernat i Oller, 14-16",
        "latitude": 41.72740779,
        "longitude": 1.81923091,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "92",
        "name": "Jardins de Pedro Muñoz Seca",
        "address": "Arquitectura, 1",
        "latitude": 41.43060441,
        "longitude": 2.14392148,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "95",
        "name": "Casal Cívic i Comunitari Terrassa - Casal",
        "address": "C. de Wagner, 2",
        "latitude": 41.5706352,
        "longitude": 2.0022225,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "96",
        "name": "Casal Cívic i Comunitari Barcelona - Trinitat Vella",
        "address": "C. de la Madriguera, 38-42, baixos",
        "latitude": 41.4496433,
        "longitude": 2.1914032,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "97",
        "name": "Parc de Guernika",
        "address": "C. Álava - C. Burgos",
        "latitude": 41.56521507,
        "longitude": 2.04216374,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "99",
        "name": "Piscines del Centre Esportiu Municipal Les Corts",
        "address": "Trav. de Les Corts, 252-254",
        "latitude": 41.38569319,
        "longitude": 2.1341933,
        "openHours": "Juliol i Agost: dl. a dv. 06:30 - 23:00 | ds. 08:00 - 20:00 | dg. 08:00 - 20:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "100",
        "name": "Seu Districte Eixample",
        "address": "C. Aragó, 311",
        "latitude": 41.39578127,
        "longitude": 2.16942481,
        "openHours": "Juliol i Setembre: dl. a dv. 07:30 - 18:00 || Agost: dl. a dv. 07:30 - 15:00",
        "hasWater": false
      },
      {
        "id": "102",
        "name": "Parc del carrer Aneto (Ximelis)",
        "address": "Parc del C. Aneto (Ximelis)",
        "latitude": 41.4946474,
        "longitude": 2.00535784,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "103",
        "name": "Oficina d’Atenció Ciutadana de Les Torres (OADF, ODE i Sector II de Serveis Socials)",
        "address": "Rblt. de Joan Miró, s/n, 08191 Rubí",
        "latitude": 41.48573096,
        "longitude": 2.03047463,
        "openHours": "dl., dt., dc. i dv. 09:00 - 14:00 | dj. 09:00 - 14:00 i 16:00 - 19:30 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "104",
        "name": "Carretera Antiga d'Horta",
        "address": "Ctra. Antiga d'Horta, 7",
        "latitude": 41.39383842,
        "longitude": 2.18021244,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "105",
        "name": "Casal de la gent gran",
        "address": "C. Montsià, 46",
        "latitude": 41.58762814,
        "longitude": 2.23896406,
        "openHours": "16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "108",
        "name": "CEM Vintró",
        "address": "C. Consell de Cent",
        "latitude": 41.40668966,
        "longitude": 2.18629809,
        "openHours": "Juliol i Setembre: Indefinit || Agost: dl. a dv. 07:00 - 22:30 | ds. 09:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "109",
        "name": "Sala de cultura",
        "address": "Mas l'Esperança, s/n",
        "latitude": 41.94011202,
        "longitude": 2.24386005,
        "openHours": "16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "110",
        "name": "Parc del Tramvia",
        "address": "Av. Jordana, 92",
        "latitude": 41.47157568,
        "longitude": 2.27431048,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "111",
        "name": "Biblioteca Districte 2",
        "address": "C. Sant Cosme, 157",
        "latitude": 41.56468638,
        "longitude": 2.02944373,
        "openHours": "dl., dt. i dj. 16:00 - 20:00 | dc. i dv. 09:30 - 13:30 i 16:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "112",
        "name": "Casal de barri Verdun",
        "address": "C. Luz Casanova, 4",
        "latitude": 41.44406743,
        "longitude": 2.17517027,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 14:00 i 16:00 - 21:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "114",
        "name": "Espai Montserrat Olivella",
        "address": "Calàbria, 260",
        "latitude": 41.38697365,
        "longitude": 2.14554819,
        "openHours": "Juliol i Setembre: dl. a dv. 09:15 - 13:15 i 16:30 - 19:30 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "116",
        "name": "Esplai de les Escoles velles",
        "address": "C. Jacint Verdaguer, 20, 08262 Callús",
        "latitude": 41.78224035,
        "longitude": 1.78473483,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "117",
        "name": "Casa De La Vila",
        "address": "Pl. de la vila, 5",
        "latitude": 41.53449205,
        "longitude": 2.18355951,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "118",
        "name": "Casal Cívic i Comunitari Vic - Mn. Josep Guiteras",
        "address": "C. de la Soledat, 13",
        "latitude": 41.9261305,
        "longitude": 2.2523012,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "122",
        "name": "Biblioteca Josep Jardí",
        "address": "Ptge. del Mas Granollacs, s/n, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.52737311,
        "longitude": 2.18514109,
        "openHours": "dt. 09:30 - 13:30 | dl., dc., dj. i dv. 15:30 - 20:00  || Juliol: dl. 15:30 -  20:00 | dt. a dv. 09:30 - 13:30 i 15:30 - 20:00  || Tancat del 7 al 27 d’agost",
        "hasWater": true
      },
      {
        "id": "123",
        "name": "Mercat de Besòs",
        "address": "C. Jaume Huguet, 38",
        "latitude": 41.4192029,
        "longitude": 2.21511256,
        "openHours": "Juliol i Setembre: dl. a dj. 07:30 - 14:00 | dv. 07:30 - 14:00 i 16:00 - 19:00 | ds. 07:30 - 14:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "124",
        "name": "Espai Fundació \"la Caixa\"",
        "address": "Parc Municipal, s/n, 08640 Olesa de Montserrat, Barcelona",
        "latitude": 41.54447437,
        "longitude": 1.89078648,
        "openHours": "dl. a dv. 09:45 - 12:45 i 16:00 - 20:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "128",
        "name": "Centre cívic Joan Oliver Pere Quart",
        "address": "C. Comandant Benítez, 6",
        "latitude": 41.37933209,
        "longitude": 2.12777555,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 21:45 | ds. 09:00 - 13:45 | dg. 09:00 - 13:45 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "130",
        "name": "Casal Cívic i Comunitari Sabadell - Roureda",
        "address": "C. de Costabona, s/n",
        "latitude": 41.5701946,
        "longitude": 2.0638516,
        "openHours": "dl. a dv. 09:00 - 21:00 i | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "131",
        "name": "Piscines de Casserres",
        "address": "Ctra. de l'Espunyola, s/n",
        "latitude": 42.01343951,
        "longitude": 1.8331343,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "132",
        "name": "Ajuntament de Sant Hipòlit de Voltregà",
        "address": "Pl. de la Vila, 1",
        "latitude": 42.01559817,
        "longitude": 2.23649046,
        "openHours": "10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "133",
        "name": "Biblioteca Camp de l'Arpa - Caterina Albert",
        "address": "Indústria, 295",
        "latitude": 41.41579758,
        "longitude": 2.18229795,
        "openHours": "Juliol i Setembre: dt., dj. i dv. 09:30 - 13:30 i 15:30 - 20:00 | dl. i dc. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "134",
        "name": "Jardins Tres Tombs",
        "address": "C. Calàbria, 940",
        "latitude": 41.3760567,
        "longitude": 2.16081859,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "135",
        "name": "Biblioteca Caterina Figueras",
        "address": "C. de la Font, 9",
        "latitude": 41.85039871,
        "longitude": 2.2299575,
        "openHours": "dl. a dv. 15:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "136",
        "name": "Centre cívic Avel·lí Estrenjer",
        "address": "Pl. de la Cultura, 5",
        "latitude": 41.57692023,
        "longitude": 2.00628977,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 14:00 i 16:00 a 20:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "140",
        "name": "Casal de barri La Cosa Nostra",
        "address": "C.Biure, 1",
        "latitude": 41.43386924,
        "longitude": 2.16796557,
        "openHours": "Juliol i Setembre: dl., dt. i dj. 16:30 - 21:00 | dc. i dv. 10:00 - 13:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "142",
        "name": "Mercat de Concepció",
        "address": "C. Aragó, 311 bis",
        "latitude": 41.39579883,
        "longitude": 2.16943035,
        "openHours": "Juliol i Setembre: dl. 08:00 - 15:00 | dt. a dv. 08:00 - 20:00 | ds. 08:00 - 15:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "143",
        "name": "Parc de Can Solei i Ca l'Arnús",
        "address": "C. Seu d'Urgell amb C. Méndez Núñez",
        "latitude": 41.4568018,
        "longitude": 2.25279947,
        "openHours": "07:45 - 21:00",
        "hasWater": true
      },
      {
        "id": "147",
        "name": "Jardins de l’escolale Música",
        "address": "Av. Tecla Sala, 35",
        "latitude": 41.98646779,
        "longitude": 2.31148821,
        "openHours": "09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "148",
        "name": "Centre cívic Can Verdaguer",
        "address": "C. de Piferrer, 94-100",
        "latitude": 41.43408576,
        "longitude": 2.17918271,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 14:00 i 16:00 - 21:30 | ds. 10:00 - 14:00 i 16:30 - 21:30 || Agost: dl. a dv. (6, 8, 13, 22 i 27 i 29 d’agost) 16:00 - 18:00",
        "hasWater": false
      },
      {
        "id": "150",
        "name": "Associació de veïns Passeig i rodalies",
        "address": "C. Jaume I, 8, entresòl",
        "latitude": 41.72523958,
        "longitude": 1.82332377,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "151",
        "name": "Piscina municipal",
        "address": "C. Jaume Balmes, 45",
        "latitude": 41.99409192,
        "longitude": 2.41578629,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "152",
        "name": "Fundació Festa Major de Gràcia - Can Musons",
        "address": "C. de l'Alzina, 9",
        "latitude": 41.40607401,
        "longitude": 2.15664197,
        "openHours": "Juliol: dl. a dv. 16:30 - 20:30 || Agost: dl. a dv. 10:00 - 21:00 | a partir del 11 d'agost | ds. 10:00 - 21:00 | de l'1 fins al 21 d'agost | dg. 10:00 - 21:00 | de l'1 al 21 d'agost || Setembre: Tancat",
        "hasWater": false
      },
      {
        "id": "154",
        "name": "Casal de gent gran Joan Maragall",
        "address": "C. Bermejo, 1",
        "latitude": 41.41336711,
        "longitude": 2.21749208,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:30 i 16:00 - 20:00 || Agost: dl. a dv. 16:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "155",
        "name": "La Bassa",
        "address": "Camí de Can Quadres, 179",
        "latitude": 41.53779115,
        "longitude": 2.12563901,
        "openHours": "10:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "156",
        "name": "Museu d'Història de Barcelona - Avantcambra Saló del Tinell",
        "address": "Pl. del Rei, 10",
        "latitude": 41.38427655,
        "longitude": 2.1773409,
        "openHours": "Juliol i Agost: dt. a dg. 10:00 - 19:00 || Setembre: dt. a dg. 11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "157",
        "name": "Escola Bressol Municipal El Cargol",
        "address": "C. Mossèn Josep Bundó, 6",
        "latitude": 41.42708573,
        "longitude": 2.1672035,
        "openHours": "Juliol: Tancat | ds. 10:30 - 13:00 || Agost: Tancat || Setembre: Tancat | Fins el 14: ds. 10:30 - 13:00",
        "hasWater": true
      },
      {
        "id": "158",
        "name": "Parc dels Ametllers",
        "address": "Pg. de la Florida, 08130 Santa Perpètua de Mogoda, Barcelona",
        "latitude": 41.52555448,
        "longitude": 2.18884863,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "160",
        "name": "Parc de la Pegaso",
        "address": "C. de la Sagrera, 179-197",
        "latitude": 41.42731928,
        "longitude": 2.18915467,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "162",
        "name": "Casal de la gent gran Maria Aurelia Campmany",
        "address": "Pg. de la Generalitat",
        "latitude": 41.45134828,
        "longitude": 1.97052324,
        "openHours": "dl. a dv. 09:30 - 12:30 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "163",
        "name": "Font Lúdica del Parc de Can Sauleda",
        "address": "C. Llinars, 325",
        "latitude": 41.63860856,
        "longitude": 2.37394644,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "164",
        "name": "Plaça Divina Pastora",
        "address": "Pl. Divina Pastora",
        "latitude": 41.93103051,
        "longitude": 2.26054215,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "167",
        "name": "Parc Torrents i Lladó",
        "address": "Av. Martí Pujol, 614",
        "latitude": 41.46188929,
        "longitude": 2.23928572,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "168",
        "name": "Parc del Laberint d'Horta",
        "address": "Pg. Castanyers, 1",
        "latitude": 41.44013063,
        "longitude": 2.14551765,
        "openHours": "dl. a dv. 10:00 - 21:00 | ds. 10:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "170",
        "name": "Casal Cívic i Comunitari Sant Joan Despí",
        "address": "C. de Rius i Taulet, 4",
        "latitude": 41.3667335,
        "longitude": 2.054388,
        "openHours": "dl. a dv.,de 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "171",
        "name": "Centre d'Atenció Integral (CAI) Marina",
        "address": "Foc, 97",
        "latitude": 41.35951603,
        "longitude": 2.14525898,
        "openHours": "Juliol i Setembre: dl., dc. i dv. 08:30 - 19:30. | dt. i dj. 08:30 - 13:30 i 15:00 - 19:30 | ds. 09:30 - 13:30 || Agost: dl. a dv. 08:30 - 14:30",
        "hasWater": true
      },
      {
        "id": "172",
        "name": "Piscina municipal",
        "address": "Ctra. de Ribes, s/n",
        "latitude": 41.71485491,
        "longitude": 2.26999693,
        "openHours": "11:00 - 20.00",
        "hasWater": false
      },
      {
        "id": "173",
        "name": "Casal Cívic i Comunitari Cornellà de Llobregat - Fontsanta",
        "address": "Pl. de Gandesa, s/n",
        "latitude": 41.3596847,
        "longitude": 2.0572866,
        "openHours": "dl. a dv. 14:30 - 21:30",
        "hasWater": true
      },
      {
        "id": "174",
        "name": "Centre cívic - La Creueta",
        "address": "Parc del Doctor Miró, s/n, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.53658202,
        "longitude": 2.17725323,
        "openHours": "dl. a dv. 15:00 - 22:00 || Juliol: dl. a dj. 15:00 - 22:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "175",
        "name": "Piscines Fontsanta",
        "address": "C. del Marquès de Monistrol, 30",
        "latitude": 41.37079777,
        "longitude": 2.07053041,
        "openHours": "dl. a dv. 11:00 - 20:00 | ds., dg. i festius 10:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "177",
        "name": "Biblioteca La Sagrera-Marina Clotet",
        "address": "C. de Josep Soldevila, 9",
        "latitude": 41.42590663,
        "longitude": 2.1937809,
        "openHours": "Juliol i Setembre: dt., dc., dj. i dv. 09:30 - 13:30 i 15:30 - 20:00 | dl. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "178",
        "name": "Casal jove - Can Rivière",
        "address": "C. Mare de Déu de Montserrat, 45",
        "latitude": 41.57213754,
        "longitude": 2.4846893,
        "openHours": "09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "179",
        "name": "CEM Nova Icària",
        "address": "Av. Icària",
        "latitude": 41.39239419,
        "longitude": 2.1980204,
        "openHours": "dl. a dv. 07:00 - 23:00 | ds. 08:00 - 22:00 | dg. 08:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "180",
        "name": "Piscina Palafolls",
        "address": "Trav. de les Esplanes, s/n",
        "latitude": 41.67192409,
        "longitude": 2.75153803,
        "openHours": "10:00 -  19:00",
        "hasWater": false
      },
      {
        "id": "181",
        "name": "Parc de la Font Cuitora",
        "address": "C.Pau Casals, s/n",
        "latitude": 41.52678896,
        "longitude": 1.68380382,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "182",
        "name": "Escoles Velles (sala Polivalent)",
        "address": "Pl. dels estudis, s/n",
        "latitude": 41.75075335,
        "longitude": 2.12005363,
        "openHours": "dl. a ds. 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "184",
        "name": "Casal de gent gran Vall Hebron",
        "address": "Arquitecte Moragas, 5",
        "latitude": 41.43234776,
        "longitude": 2.14680751,
        "openHours": "Juliol: dl. a dv. 09:30 - 14:00 | ds. 16:00 - 20:00 | dg. 16:00 - 20:00 || Agost: Tancat || Setembre: dl. a dv. 09:30 - 13:30 i 16:00 - 20:00 | ds. 16:00 - 20:00 | dg. 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "185",
        "name": "Casal barri Ateneu el Poblet",
        "address": "Nàpols, 268",
        "latitude": 41.40234694,
        "longitude": 2.17037651,
        "openHours": "Juliol: dl. - dv. 10:00 - 15:00 i 17:00 - 21:30 || Agost: Tancat || Setembre: Des del 9: dl. a dv. 09:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "186",
        "name": "Jardins de Can Targa",
        "address": "C. Can Targa, s/n",
        "latitude": 41.47641871,
        "longitude": 2.3064563,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "188",
        "name": "Piscines del Centre Esportiu Municipal Can Toda",
        "address": "C. Ramiro de Maeztu, 25",
        "latitude": 41.4153521,
        "longitude": 2.15816408,
        "openHours": "Juliol i Agost: dl. a dv. 09:00 - 20:00 | ds. 09:00 - 20:00 | dg. 09:00 - 15:30 || Setembre: dl. a dv. 08:00 - 21:00 | ds. 08:00 - 21:00 | dg. 08:00 - 15:30",
        "hasWater": false
      },
      {
        "id": "189",
        "name": "Plaça del Veïnat (zona de plataners)",
        "address": "C. Terol, s/n",
        "latitude": 41.48741041,
        "longitude": 2.04113431,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "190",
        "name": "Piscina d'estiu",
        "address": "C. de l'Urgell, 90, 08640 Olesa de Montserrat, Barcelona",
        "latitude": 41.55443421,
        "longitude": 1.89129347,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "191",
        "name": "Casal Cívic i Comunitari Barcelona - La Pau",
        "address": "Pl. de la Pau, 2",
        "latitude": 41.4348465,
        "longitude": 2.1946244,
        "openHours": "dl. a dv. 09:00 - 14:00 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "192",
        "name": "Bosc de la Torre",
        "address": "C. Mar Adriàtic, 2, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.54599741,
        "longitude": 2.18060806,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "200",
        "name": "Plaça Catalunya",
        "address": "Av. Barcelona, s/n",
        "latitude": 41.56668167,
        "longitude": 2.02562548,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "202",
        "name": "Biblioteca Ferrer i Guàrdia",
        "address": "C. Hort de la Rectoria, s/n",
        "latitude": 41.49332515,
        "longitude": 2.2948243,
        "openHours": "dl. a dj. 15:00 - 20:00 | dv. 10:00 - 13:30 i 15:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "203",
        "name": "Parc Espanya Industrial",
        "address": "C. de Muntadas, 1",
        "latitude": 41.37781648,
        "longitude": 2.14087975,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "204",
        "name": "Plaça Federico Garcia Lorca",
        "address": "C. de Talamanca, 35",
        "latitude": 41.57369309,
        "longitude": 2.0365246,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "205",
        "name": "Piscines del Centre Esportiu Municipal Can Caralleu",
        "address": "C. dels Esports, 2-8",
        "latitude": 41.40156094,
        "longitude": 2.111093,
        "openHours": "Juliol i Setembre: dl. a dv. 06:45 - 22:00 | ds. 08:00 - 20:00 | dg. 08:30 - 18:00 || Agost: dl. a dv. 08:00 - 21:00 | ds. 08:00 - 20:00 | dg. 09:00 - 18:00",
        "hasWater": false
      },
      {
        "id": "206",
        "name": "Casal de la gent gran de la Colònia Güell",
        "address": "C. Claudi Güell, 3",
        "latitude": 41.36875244,
        "longitude": 2.02772415,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "208",
        "name": "Casal Cívic i Comunitari Llinars del vallès",
        "address": "C. Ramon y Cajal - Av. de Granollers",
        "latitude": 41.6375444,
        "longitude": 2.3907059,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 16:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "210",
        "name": "Casal de la gent gran",
        "address": "C. Sant Josep, 36",
        "latitude": 41.57268172,
        "longitude": 1.63946252,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "211",
        "name": "Parròquia de Sant Vicenç de Sarrià",
        "address": "Pl. Sarrià, 10",
        "latitude": 41.3998479,
        "longitude": 2.12151986,
        "openHours": "dl. a dv. 09:00 - 20:00 | ds. 11:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "213",
        "name": "Edifici ajuntament",
        "address": "Pl. Ajuntament, s/n,  08255 Castellfollit del Boix",
        "latitude": 41.66678253,
        "longitude": 1.68320373,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "215",
        "name": "Casal Cívic i Comunitari Terrassa - Sant llorenç",
        "address": "Camí Font de les Canyes, 15",
        "latitude": 41.5797875,
        "longitude": 2.0263177,
        "openHours": "dl. a dv. 15:00 - 21:30",
        "hasWater": true
      },
      {
        "id": "216",
        "name": "Espai de gent gran Esquerra de l'Eixample",
        "address": "Rosselló, 78-80",
        "latitude": 41.38691402,
        "longitude": 2.14903699,
        "openHours": "Juliol i Setembre: dl. a dv. 09:15 - 13:15 i 16:30 - 19:30 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "218",
        "name": "Casal de gent gran Bon Pastor",
        "address": "C. Ardevol, s/n",
        "latitude": 41.43809832,
        "longitude": 2.20518693,
        "openHours": "Juliol: dl. a dv. 09:30 - 13:00 i 16:00 - 19:30 || Agost: dl. a dv. 16:00 - 20:00 || Setembre: dl. a dv. 09:30 - 13:00 i 16:00 - 19:30 | ds. 10:00 - 13:00 i 16:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "219",
        "name": "Equipament socioesportiu La Cogullada",
        "address": "Av. de Joaquim de Sagrera, 15",
        "latitude": 41.55461375,
        "longitude": 2.00243426,
        "openHours": "09:00 - 11:00 i 16:30 - 20:30 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "220",
        "name": "Casal Cívic i Comunitari Montcada i Reixac",
        "address": "Rbla. dels Països Catalans, s/n",
        "latitude": 41.4885174,
        "longitude": 2.1841403,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "222",
        "name": "Escola de les Aigües",
        "address": "C. Sardenya, 420 (entrada per C.Taxdirt)",
        "latitude": 41.40899169,
        "longitude": 2.16641331,
        "openHours": "Juliol i Setembre: Tancat || Agost: dl. a dv. 17:30 - 20:30 | ds. 17:30 - 20:30 | dg. 17:30 - 20:30",
        "hasWater": true
      },
      {
        "id": "225",
        "name": "Piscina municipal de Les Arenes",
        "address": "C. Tibidabo, 60",
        "latitude": 41.57095518,
        "longitude": 2.03889924,
        "openHours": "10:10 - 14:30 i 15:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "228",
        "name": "Piscines del Centre Esportiu Municipal Sagrada Família",
        "address": "C. Cartagena, 231-239",
        "latitude": 41.40725371,
        "longitude": 2.17931421,
        "openHours": "Juliol: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 15:00 i 17:00 - 20:00 | dg. 09:00 - 15:30 || Agost: dl. a dv. 07:00 - 23:00 | ds. 09:00 - 15:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "229",
        "name": "Oficina de turisme",
        "address": "Pl. Major, 10",
        "latitude": 41.72358836,
        "longitude": 1.82745709,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "230",
        "name": "Jardins de la Tamarita",
        "address": "Pg. Sant Gervasi, 47-49",
        "latitude": 41.41088475,
        "longitude": 2.13549421,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": false
      },
      {
        "id": "231",
        "name": "Centre de recursos associatius",
        "address": "Pl. Anselm Clavé, 12",
        "latitude": 41.44726686,
        "longitude": 1.97463889,
        "openHours": "17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "232",
        "name": "Biblioteca Esteve Paluzie",
        "address": "Pl. Constitució, s/n",
        "latitude": 41.52111969,
        "longitude": 2.12108065,
        "openHours": "dl., dt. i dc. 15:30 - 20:00 | dj. i dv. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "233",
        "name": "Casal Cívic i Comunitari Badalona - Salut alta",
        "address": "C. de Pau Piferrer, 109",
        "latitude": 41.4469345,
        "longitude": 2.2193172,
        "openHours": "Juliol: 09:00 - 15:00  || Agost: dl. a dv. 09:00 - 14:00 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "234",
        "name": "Jardins 1 D'octubre",
        "address": "Pl. Prat de la Riba",
        "latitude": 41.75132341,
        "longitude": 2.11971074,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "237",
        "name": "La Lleialtat Santsenca",
        "address": "C. d'Olzinelles, 31",
        "latitude": 41.37289931,
        "longitude": 2.13666487,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 21:00 | ds. 10:00 - 14:00 i 16:00 - 21:00 || Agost: dl. a dv. 10:00 - 21:00 | fins el 21 d'agost | ds. 10:00 - 14:00 i 16:00 - 21:00 | Tancat fins el 21 d'agost",
        "hasWater": true
      },
      {
        "id": "238",
        "name": "Associació de veïns del barri de Sant Pau",
        "address": "C. Cardener, 12 -14",
        "latitude": 41.7145811,
        "longitude": 1.82817842,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "239",
        "name": "Centre cívic Can Deu",
        "address": "C. Portal de la Floresta, 24, 08207 Sabadell, Barcelona",
        "latitude": 41.57863348,
        "longitude": 2.08535625,
        "openHours": "09:00 - 14:00 i 15:30 - 21:00",
        "hasWater": false
      },
      {
        "id": "241",
        "name": "La Ciba",
        "address": "Pg. de Llorenç Serra, 64, 08921 Santa Coloma de Gramenet, Barcelona",
        "latitude": 41.44995892,
        "longitude": 2.20354293,
        "openHours": "08:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "243",
        "name": "Museu Frederic Marès",
        "address": "Pl. Sant Iu, 5-6",
        "latitude": 41.38418355,
        "longitude": 2.17680507,
        "openHours": "dt. a dg. 10:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "244",
        "name": "Escola Bressol Municipal Valldaura",
        "address": "Pg. Valldaura, 18",
        "latitude": 41.43710539,
        "longitude": 2.15637551,
        "openHours": "Juliol i Agost: Tancat | ds. 10:30 - 13:00 || Setembre: Tancat | Fins el 14: ds. 10:30 - 13:00",
        "hasWater": true
      },
      {
        "id": "245",
        "name": "La Devesa de l'Àrea Central",
        "address": "Av. Pau Casals, 4",
        "latitude": 41.63985272,
        "longitude": 2.40252967,
        "openHours": "07:00 - 23:00",
        "hasWater": true
      },
      {
        "id": "246",
        "name": "Jardins de Montserrat Roig",
        "address": "C. del Rosselló, 488",
        "latitude": 41.40869089,
        "longitude": 2.17884574,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "247",
        "name": "Casal Catalunya",
        "address": "C. Prat de la Riba, 17",
        "latitude": 41.61145983,
        "longitude": 2.0915889,
        "openHours": "10:00 - 13:00 i 15:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "248",
        "name": "Centre d'innovació Anoia",
        "address": "C. dels impressors, 12, Vilanova del Camí",
        "latitude": 41.57246534,
        "longitude": 1.65660375,
        "openHours": "08:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "250",
        "name": "Cap Sant Andreu de la Barca",
        "address": "Av. Constitució, 37",
        "latitude": 41.44991573,
        "longitude": 1.96571351,
        "openHours": "dl. a dv. 08:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "251",
        "name": "Parc de Catalunya",
        "address": "C. de Josep Carner, 32, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.52794613,
        "longitude": 2.18026977,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "252",
        "name": "Biblioteca Mossen Cinto Verdaguer",
        "address": "Av. Catalunya, 9",
        "latitude": 41.55441419,
        "longitude": 1.6754238,
        "openHours": "16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "254",
        "name": "Biblioteca Armand Cardona",
        "address": "C. Menendez Pelayo, 15-17",
        "latitude": 41.22203249,
        "longitude": 1.71463179,
        "openHours": "10:00 - 14:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "256",
        "name": "Mercat de Les Corts",
        "address": "Trav. de les Corts, 215",
        "latitude": 41.38381119,
        "longitude": 2.12985716,
        "openHours": "Juliol i Setembre: dl. a dj. 08:00 - 14:00 | dv. 08:00 - 19:30 | ds. 08:00 - 14:30 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "257",
        "name": "Hospital de Sant Pau",
        "address": "C. Sant Quintí, 89",
        "latitude": 41.41511563,
        "longitude": 2.17358715,
        "openHours": "dl. a dv. 06:00 - 22:00 | ds. 06:30 - 22:00 | dg. 06:30 - 22:00",
        "hasWater": true
      },
      {
        "id": "258",
        "name": "Plaça de les Moreres",
        "address": "C. Mallorca, s/n",
        "latitude": 41.49511648,
        "longitude": 2.0391695,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "259",
        "name": "Casal Cívic i Comunitari Canovelles - Can Palots",
        "address": "C. Sant Jordi - ctda. Pg. de Lluís Companys",
        "latitude": 41.61821,
        "longitude": 2.2789029,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "261",
        "name": "CEM El Carmel",
        "address": "C. Pedrell",
        "latitude": 41.42320722,
        "longitude": 2.15857715,
        "openHours": "dl. a dv. 07:00 - 22:00 | ds. 09:00 - 14:30 | dg. 09:00 - 14:30",
        "hasWater": false
      },
      {
        "id": "262",
        "name": "Els Roures Parc",
        "address": "Ctra. de Viladrau, s/n, 08553 Seva, Barcelona",
        "latitude": 41.83459075,
        "longitude": 2.27382264,
        "openHours": "10:30 - 19:00",
        "hasWater": false
      },
      {
        "id": "265",
        "name": "Casal de barri Cardener",
        "address": "C. Cardener, 45",
        "latitude": 41.41008054,
        "longitude": 2.15698885,
        "openHours": "Juliol: dl. a dj. 10:00 - 13:00 i 16:00 - 20:00 | dv. 10:00 - 13:00 i 16:00 - 18:00 || Agost: Tancat || Setembre: dl. a dv. 10:00 - 13:00 i 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "266",
        "name": "Parc de l’Horta Vermella",
        "address": "Parc de l’Horta Vermella",
        "latitude": 41.92226414,
        "longitude": 2.26095224,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "267",
        "name": "Biblioteca de Lloreda",
        "address": "Av. Catalunya, 56-62",
        "latitude": 41.45016419,
        "longitude": 2.23058722,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "268",
        "name": "Parc de La Linera",
        "address": "Pg. Joan Miró, 7, 08150 Parets del Vallès",
        "latitude": 41.57529604,
        "longitude": 2.2331026,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "270",
        "name": "Casal de joves El Kaliu",
        "address": "Pg. de l'Església, 1",
        "latitude": 41.58543728,
        "longitude": 2.23910584,
        "openHours": "16:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "271",
        "name": "Biblioteca Sud",
        "address": "Pg. dels Almogàvers, 49",
        "latitude": 41.53023744,
        "longitude": 2.11965094,
        "openHours": "15:30 - 20:30",
        "hasWater": false
      },
      {
        "id": "273",
        "name": "Poliesportiu municipal Gornal",
        "address": "C. de Can Trias, 20",
        "latitude": 41.36025307,
        "longitude": 2.11772894,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "274",
        "name": "Piscina municipal Casino del Racó",
        "address": "C. Brutau, 19",
        "latitude": 41.62169259,
        "longitude": 2.06878386,
        "openHours": "09:00-14:00 i 16:00-22:00",
        "hasWater": true
      },
      {
        "id": "276",
        "name": "Piscina del Centre Municipal Tennis Vall Hebron",
        "address": "Pg. Vall d'Hebron, 178-196",
        "latitude": 41.42974749,
        "longitude": 2.14547205,
        "openHours": "dl. a dv. 10:00 - 20:00 | ds. 10:00 - 19:00 | dg. 10:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "277",
        "name": "Biblioteca Francesca Bonnemaison",
        "address": "Sant Pere més Baix, 7",
        "latitude": 41.38649127,
        "longitude": 2.17617555,
        "openHours": "dt. i dv. 09:30 - 13:30 | dl., dt., dj. I dv. 15:00 - 20:00 | dc. 09:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "279",
        "name": "Edifici del Bosquet De Can Sedó",
        "address": "C. Rocacorba, s/n (dins del Bosquet de Can Sedó)",
        "latitude": 41.74967913,
        "longitude": 2.12013094,
        "openHours": "dl. a dv. 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "280",
        "name": "Centre social St Joan Baptista",
        "address": "C. Piscina, s/n",
        "latitude": 41.53412739,
        "longitude": 1.65924413,
        "openHours": "15:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "281",
        "name": "Casal de gent gran Josep Trueta",
        "address": "Reina Amàlia, 31",
        "latitude": 41.37691981,
        "longitude": 2.16725115,
        "openHours": "Agost i Setembre: dl. a dv. 10:00 - 12:30 i 15:00 - 19:30 | ds. 10:00 -12:30 i 15:00 - 19:30 | dg. 10:00 - 12:30 i 15:00 - 19:30 || Juliol: dl. a dv. 10:00 - 12:30 i 15:00 - 19:30 | ds. 10:00 - 12:30 i 15:00 - 19:30 | dg. 10:00 - 12:30 i 15:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "282",
        "name": "Jardins Constança d'Aragó",
        "address": "C. Roger de Flor, 194",
        "latitude": 41.39905755,
        "longitude": 2.17298054,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "283",
        "name": "Parc del Nord",
        "address": "Parc del Nord",
        "latitude": 41.57093642,
        "longitude": 2.01341854,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "284",
        "name": "Mercat de Santa Caterina",
        "address": "Av. Francesc Cambó, 16",
        "latitude": 41.38635702,
        "longitude": 2.17816109,
        "openHours": "Juliol i Setembre: dl. i dc. 07:30 - 15:30 | dt., dj. i dv. 07:30 - 20:30 | ds. 07:30 - 15:30 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "287",
        "name": "Casal Cívic i Comunitari Mataró - Jaume Terradas",
        "address": "C. d'Argentona, 59-61",
        "latitude": 41.5406137,
        "longitude": 2.4385658,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 13:30 i 15:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "289",
        "name": "Plaça Doctor Robert i Passeig Comte d'Egara",
        "address": "Pl. Doctor Robert",
        "latitude": 41.56333652,
        "longitude": 2.0169851,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "292",
        "name": "Parc de Marianao",
        "address": "C. Lledoners, 1",
        "latitude": 41.35245004,
        "longitude": 2.02367147,
        "openHours": "09:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "293",
        "name": "Parc de l'Estació del Nord",
        "address": "C. de Nàpols, 70",
        "latitude": 41.39335135,
        "longitude": 2.18357601,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": false
      },
      {
        "id": "294",
        "name": "Plaça de Pep Rovira",
        "address": "Pl. de Pep Rovira",
        "latitude": 41.48796776,
        "longitude": 2.02908438,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "297",
        "name": "Biblioteca Joan Margarit",
        "address": "C. Carles Mercader, 17",
        "latitude": 41.38723126,
        "longitude": 2.0758695,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "298",
        "name": "Entorn del Pou de Glaç de Canyamars",
        "address": "Pou de Glaç de Canyamars",
        "latitude": 41.60415043,
        "longitude": 2.45435641,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "299",
        "name": "Piscines del Centre Esportiu Municipal Joan Miró",
        "address": "C. Diputació, 17-19",
        "latitude": 41.37845784,
        "longitude": 2.15098271,
        "openHours": "Juliol: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 21:00 | dg. 09:00 - 15:00 || Agost: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:00 | dg. 09:00 - 15:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "301",
        "name": "Piscina municipal",
        "address": "C. Escorrals",
        "latitude": 41.77407637,
        "longitude": 1.43682395,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "302",
        "name": "Biblioteca de la Facultat de Matemàtiques i Estadística (UPC)",
        "address": "C. Pau Gargallo, 14",
        "latitude": 41.38352946,
        "longitude": 2.11583859,
        "openHours": "Juliol: dl.a dv.  09:00 - 14:00 || Agost: Tancat || Setembre: Del 2-6: dl. a dv. 09:00 - 14:00 | Després: dl. a dj. 09:00 - 20:00 | dv. 09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "303",
        "name": "Piscina municipal",
        "address": "Av. Centenari Amadeu Vives, 38",
        "latitude": 41.56616654,
        "longitude": 1.82452484,
        "openHours": "11:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "305",
        "name": "Torrent de les Abelles",
        "address": "C. Luxemburg - Pg. de la Riera",
        "latitude": 41.48354,
        "longitude": 2.02885,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "306",
        "name": "Casal de la gent gran",
        "address": "Local 6, Baixos Bloc 4 (Pl. Sant Miquel del Cros)",
        "latitude": 41.53163845,
        "longitude": 2.41908219,
        "openHours": "dl. a dv. 10:00 - 13:00",
        "hasWater": false
      },
      {
        "id": "307",
        "name": "Espai del Cafè de les Persones Grans i Sala de Tallers",
        "address": "C. Ravalet, 31",
        "latitude": 41.70619125,
        "longitude": 1.5417927,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "309",
        "name": "Casal de gent gran de Can Malet",
        "address": "C. Sant Felip, 2",
        "latitude": 41.47985316,
        "longitude": 2.31930974,
        "openHours": "dl. a dv. 10:00 - 12:30 i 16:30 - 19:30 | dg. 10:00 - 12:30",
        "hasWater": true
      },
      {
        "id": "310",
        "name": "Casal de la gent gran",
        "address": "Mas l'Esperança, s/n",
        "latitude": 41.94011202,
        "longitude": 2.24386005,
        "openHours": "16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "311",
        "name": "Parc Jaume Balmes",
        "address": "Parc Jaume Balmes",
        "latitude": 41.92673874,
        "longitude": 2.25374517,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "312",
        "name": "Casal Cívic i Comunitari Sabadell - Gràcia",
        "address": "C. de la Reina Elionor, 110",
        "latitude": 41.5383422,
        "longitude": 2.0987139,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "315",
        "name": "Parc Guineueta",
        "address": "Pl. de la República, 9",
        "latitude": 41.44021934,
        "longitude": 2.17338365,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "317",
        "name": "Parc del Llac",
        "address": "Ptge. Bellresguard, s/n",
        "latitude": 41.47873777,
        "longitude": 2.30359728,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "318",
        "name": "Biblioteca Nou barris",
        "address": "Pl. Major de Nou Barris, 2",
        "latitude": 41.43684455,
        "longitude": 2.17122962,
        "openHours": "dt., dj. i dv. 09:30 - 20:30 | dl. i dc. 09:30 - 13:30 i 15:30 - 20:30 | Sala d'estudi: dl. a dj. 20:30 - 00:00 | ds. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "320",
        "name": "Casal de gent gran Joan Casanelles",
        "address": "C. Concili de Trento, 35",
        "latitude": 41.41177093,
        "longitude": 2.19309782,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:30 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "322",
        "name": "Piscina municipal",
        "address": "C. Serrarica, s/n",
        "latitude": 41.87216381,
        "longitude": 2.18303437,
        "openHours": "dl. a dg. 11:00 - 14:00 i 16:00 - 20:00 || Indefinit del 15/06 al 31/08",
        "hasWater": true
      },
      {
        "id": "324",
        "name": "Punt d'Activitat de Creu Roja a Sants-Montjuïc",
        "address": "C. Francesc Boix Campo, 6",
        "latitude": 41.36110862,
        "longitude": 2.13544595,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 14:00 i 15:30 - 18:30 || Agost: dl. a dv. 08:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "327",
        "name": "Biblioteca Bac de roda",
        "address": "C. Bac de roda, 1 bis",
        "latitude": 41.98145337,
        "longitude": 2.30917258,
        "openHours": "Fins 23/06: Matins: dt., dj. i ds. 10:00 - 13:30 | Tardes: dll. a dv. 15:30 - 20:00 || 25/06 a 15/09: Matins: dt., dj. i dv. 10:00 - 13:30 | Tardes: dll. a dj. 15:30 - 20:00 || Tancat per vacances del 12 al 25 d’agost",
        "hasWater": true
      },
      {
        "id": "329",
        "name": "Casal Cívic i Comunitari Granollers - Font verda",
        "address": "Pg. de la Muntanya, 23",
        "latitude": 41.6067968,
        "longitude": 2.2894579,
        "openHours": "dl. a dv. 09:00 - 14:00 i 15:00 - 21:00 | ds. 10:00 - 13:30 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "330",
        "name": "Lluïsos de Gràcia",
        "address": "Pl. del Nord, 7-10",
        "latitude": 41.40716971,
        "longitude": 2.15537559,
        "openHours": "Juliol: dl. a dj. 09:00 - 23:45 | dv. 09:00 - 00:45 | ds. 09:00 - 00:45 || Agost: Tancat || Setembre: dl. a dj. 09:00 - 23:45 | dv. 09:00 - 00:45 | ds. 09:00 - 00:45 | dg. 09:00 - 21:30",
        "hasWater": true
      },
      {
        "id": "332",
        "name": "Casa Museu Lluís Domènech i Montaner",
        "address": "Ra. Gavarra, 2",
        "latitude": 41.58907045,
        "longitude": 2.58126852,
        "openHours": "dt., dc., dj. i dg. 10:00 - 14:00 | dv. i ds. 10:00 - 14:00 i 16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "334",
        "name": "Parc Torrent de la Romeua",
        "address": "Torrent de la Romeua, 19, 08207 Sabadell, Barcelona",
        "latitude": 41.56608854,
        "longitude": 2.08311343,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "335",
        "name": "Ajuntamnet Argentona - oficines OAC",
        "address": "C. Gran, 59",
        "latitude": 41.55558797,
        "longitude": 2.40026238,
        "openHours": "08:30 - 14:00",
        "hasWater": false
      },
      {
        "id": "336",
        "name": "Casal Cívic i Comunitari Barcelona - Prosperitat",
        "address": "C. de Pablo Iglesias, 8",
        "latitude": 41.4418858,
        "longitude": 2.1759321,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 15:00 | dg. 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "337",
        "name": "Casal de la gent gran Bellvitge",
        "address": "Pg. Bellvitge, 12",
        "latitude": 41.35446712,
        "longitude": 2.11241745,
        "openHours": "10:00 - 13:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "338",
        "name": "Piscina del Centre Esportiu Municipal Bon Pastor",
        "address": "C. Costa Daurada, 12",
        "latitude": 41.43818368,
        "longitude": 2.20173146,
        "openHours": "Juliol i Setembre: dl. a dv. 07:00 - 22:00 | ds. 10:00 - 18:00 | dg. 10:00 - 18:00 || Agost: dl. a dv. 10:00 - 18:00 | ds. 10:00 - 18:00 | dg. 10:00 - 18:00",
        "hasWater": false
      },
      {
        "id": "341",
        "name": "Biblioteca Vallcarca i els Penitents",
        "address": "Pg. Vall d'Hebron 65-69",
        "latitude": 41.42003912,
        "longitude": 2.13967505,
        "openHours": "Juliol i Setembre: dt., dj. i dv. 09:30 - 13:30 i 15:30 - 20:00 | dl. i dc. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "345",
        "name": "Jardins de Safo",
        "address": "Llança, 48",
        "latitude": 41.38065418,
        "longitude": 2.14599409,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "347",
        "name": "Parc Creueta del Coll",
        "address": "Pg. de la Mare de Déu del Coll, 77",
        "latitude": 41.41912569,
        "longitude": 2.1462902,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "350",
        "name": "Sala local social del Pla de Rubió",
        "address": "C. Escoles, s/n",
        "latitude": 41.62581395,
        "longitude": 1.55095337,
        "openHours": "dt. a dg. 08:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "353",
        "name": "Casal de barri La Barraca del Carmel",
        "address": "C. Llobregós 107-113",
        "latitude": 41.4248574,
        "longitude": 2.15735918,
        "openHours": "Juliol: dl. a dv. 10:00 - 14:00 || Agost: Tancat || Setembre: dl. a dv. 10:00 - 14:00 i 16:00 - 21:00 | ds. Indefinit",
        "hasWater": false
      },
      {
        "id": "354",
        "name": "Piscines municipals",
        "address": "C. Industria",
        "latitude": 41.86566353,
        "longitude": 1.97431709,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "356",
        "name": "Parc de Can Vidalet",
        "address": "C. Molí, 104-108",
        "latitude": 41.37621599,
        "longitude": 2.0969547,
        "openHours": "Juny i setembre: 08:00 - 21:00 || Juliol i agost: 08:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "357",
        "name": "Llar de persones grans",
        "address": "C. Anselm Clavé, 20",
        "latitude": 41.48171388,
        "longitude": 2.26847629,
        "openHours": "dl. a dv. 09:30 - 13:00 i 16:00 - 20:00 | ds. de 16:00 - 20:00 || Agost de dl. a  dv. 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "358",
        "name": "Piscines municipals de Folgueroles",
        "address": "C. Sajolida, 1",
        "latitude": 41.93945202,
        "longitude": 2.31291308,
        "openHours": "9:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "359",
        "name": "Casal de gent gran Sant Ildefons",
        "address": "C. de Marià Cubí, 111",
        "latitude": 41.39688923,
        "longitude": 2.14744725,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 13:00 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "361",
        "name": "Piscina Sant Jordi",
        "address": "C. París, 114",
        "latitude": 41.38906292,
        "longitude": 2.14735254,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 22:00 | ds. 08:00 - 20:00 | dg. 09:00 - 14:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "362",
        "name": "Casal de la Gent Gran de Palaudàries",
        "address": "Ctra. de Palaudàries, 88",
        "latitude": 41.59191668,
        "longitude": 2.20289922,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "363",
        "name": "Casal d'avis i centre social de Bellavista",
        "address": "C. d'Extremadura, 32-38 (interior d'illa)",
        "latitude": 41.61920035,
        "longitude": 2.29674694,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "364",
        "name": "Parc Callús",
        "address": "Pg. Anselm Clavé, s/n",
        "latitude": 41.7807,
        "longitude": 1.78411013,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "365",
        "name": "Teatre municipal Cooperativa",
        "address": "Ptge. de la Cooperativa, 5",
        "latitude": 41.51676894,
        "longitude": 2.12732062,
        "openHours": "dt. a dv. 11:30 - 13:00 i 17:00 - 20:00 || Tancat les tres primeres setmanes Agost",
        "hasWater": true
      },
      {
        "id": "366",
        "name": "Ajuntament",
        "address": "C. Major, 91-93",
        "latitude": 41.74561526,
        "longitude": 1.80546108,
        "openHours": "09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "367",
        "name": "Piscina Can Marcet",
        "address": "C. de Riu-Sec, 54, 08205 Sabadell, Barcelona",
        "latitude": 41.54171246,
        "longitude": 2.0994306,
        "openHours": "10:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "368",
        "name": "Piscina municipal",
        "address": "C. Reina Sofia, s/n",
        "latitude": 41.68686716,
        "longitude": 1.7816281,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "369",
        "name": "Plaça d’Andalusia (zona de lledoners)",
        "address": "Pl. d’Andalusia (zona de lledoners)",
        "latitude": 41.50220363,
        "longitude": 2.0366037,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "372",
        "name": "CEM Can Caralleu",
        "address": "C. Esports, 2-8",
        "latitude": 41.40161553,
        "longitude": 2.1108141,
        "openHours": "Juliol i Setembre: dl. a dv. 08:00 - 23:00 | ds. 08:00 - 21:00 | dg. 08:00 - 17:00 || Agost: dl. a dv. 09:00 - 18:00 | ds. 09:00 - 18:00 | dg. 09:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "373",
        "name": "Jardins de Can Sentmenat",
        "address": "C. Can Caralleu, 6-14",
        "latitude": 41.40277213,
        "longitude": 2.1148023,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": false
      },
      {
        "id": "377",
        "name": "Casal d'avis Santa Anna - tio",
        "address": "Pl. del mil·lenari, 1",
        "latitude": 41.49675994,
        "longitude": 2.36259179,
        "openHours": "laborables 09:00 - 13:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "381",
        "name": "Sala polivalent de les Masies de Roda",
        "address": "Ctra. de Manlleu, s/n",
        "latitude": 41.99049201,
        "longitude": 2.30678342,
        "openHours": "09:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "382",
        "name": "Centre cívic Cotxeres",
        "address": "C. de Sants, 79",
        "latitude": 41.37529885,
        "longitude": 2.13689742,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 14:30 i 16:30 - 21:30 | ds. 09:00 - 14:30 i 16:00 - 21:30 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "384",
        "name": "Parc municipal",
        "address": "Av. de Santiga, 2, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.5360767,
        "longitude": 2.18308045,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "385",
        "name": "Piscina del Centre Esportiu Municipal Olímpics Vall Hebron",
        "address": "Pg. Vall Hebron, 166-176",
        "latitude": 41.42806941,
        "longitude": 2.14438199,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 23:00 | ds. 09:00 - 20:00 | dg. 09:00 - 15:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "386",
        "name": "Centre cívic Torre Llobeta",
        "address": "C. de Santa Fe, 2 bis",
        "latitude": 41.42693164,
        "longitude": 2.17396631,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 14:30 i 16:00 - 21:30 | ds. 10:00 - 14:00 i 16:00 - 21:30 || Agost: dl. a dv. 17:00 - 21:30",
        "hasWater": true
      },
      {
        "id": "390",
        "name": "Associació de veïns Font dels Capellans",
        "address": "C. Font dels Capellans octogonal 14, local 75",
        "latitude": 41.7286496,
        "longitude": 1.83787812,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "392",
        "name": "Casal Cívic i Comunitari Barcelona - Bac de roda",
        "address": "C. de Bac de Roda, 190",
        "latitude": 41.4142461,
        "longitude": 2.1774423,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "394",
        "name": "Parc Can Forcada",
        "address": "Parc Can Forcada",
        "latitude": 41.92933925,
        "longitude": 2.25145694,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "398",
        "name": "Biblioteca de l'Escola Tècnica Superior d'Enginyeria Industrial de Barcelona (UPC)",
        "address": "Av. Diagonal, 647",
        "latitude": 41.38483109,
        "longitude": 2.11525883,
        "openHours": "Juliol: dl. a dv. 08:30 - 14:00 || Agost: Tancat || Setembre: Del 2-6: dl. a dv. 08:30 - 14:00 | Després: dl. a dv. 08:30 - 20:30",
        "hasWater": true
      },
      {
        "id": "400",
        "name": "Jardins de Salvador Allende",
        "address": "Av. de Les Glòries Catalanes, 131",
        "latitude": 41.55482261,
        "longitude": 2.02725649,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "401",
        "name": "Centre de dia",
        "address": "C. de M. Segimon Tomeu, 29, 08775 Torrelavit, Barcelona",
        "latitude": 41.44320345,
        "longitude": 1.7304173,
        "openHours": "10:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "402",
        "name": "Piscines del Centre Esportiu Municipal de Sant Sebastià",
        "address": "Pl. del Mar, s/n",
        "latitude": 41.37357901,
        "longitude": 2.18874231,
        "openHours": "dl. a dv. 06:30 - 22:30 | ds. 07:00 - 22:30 | dg. 08:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "404",
        "name": "Casal Cívic i Comunitari Terrassa - Ca n'anglada",
        "address": "C. de Sant Tomàs, 2",
        "latitude": 41.5646715,
        "longitude": 2.0184381,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "405",
        "name": "Biblioteca Frederic Alfonso i Orfila",
        "address": "Pg. de l'Església, 6",
        "latitude": 41.60600318,
        "longitude": 2.13638228,
        "openHours": "10:00 - 13:30",
        "hasWater": true
      },
      {
        "id": "406",
        "name": "Parc del Centre de Poblenou",
        "address": "Av. Diagonal, 130",
        "latitude": 41.40767556,
        "longitude": 2.20091275,
        "openHours": "dl. a dv. 10:00 - 21:00 | ds. 10:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "411",
        "name": "Parc de les Aigües",
        "address": "Pl. Alfons el Savi, 3",
        "latitude": 41.4132711,
        "longitude": 2.16541887,
        "openHours": "dl. a dv. 10:00 - 21:00 | ds. 10:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "413",
        "name": "Casal Cívic i Comunitari Badalona - Nova Lloreda",
        "address": "Av. de Catalunya, s/n",
        "latitude": 41.4508006,
        "longitude": 2.2287126,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "416",
        "name": "Piscines del Centre Esportiu Municipal Mundet",
        "address": "C. Olympe de Gouges, s/n",
        "latitude": 41.43591008,
        "longitude": 2.14286296,
        "openHours": "Juliol: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:00 | dg. 09:00 - 13:30 || Agost: dl. a dv. 09:00 - 20:00 | ds. 10:00 - 14:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "417",
        "name": "Ca l'Arenys",
        "address": "C. Ca l'Arenys, s/n",
        "latitude": 41.66951086,
        "longitude": 2.2671855,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "418",
        "name": "CEM Putxet",
        "address": "C. Marmellà, 23",
        "latitude": 41.40972778,
        "longitude": 2.14129591,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "419",
        "name": "Biblioteca Sagrada Família - Josep M. Ainaud de Lasarte",
        "address": "C. de Provença, 480",
        "latitude": 41.40569984,
        "longitude": 2.17627405,
        "openHours": "dl., dc. i dj. 09:30 - 13:30 i 15:30 - 20:30 | dt. i dv. 09:30 - 20:30 | ds. 10:00 - 14:00 i 16:00 - 20:00 | dg. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "421",
        "name": "Casal de gent gran Trinitat Vella",
        "address": "Ctra. de Ribes, 85",
        "latitude": 41.45009112,
        "longitude": 2.18935358,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:00 i 16:00 - 19:30 | ds. i dg. 10:00 - 13:00 i 16:00 - 19:30 || Agost: dl. a dv. 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "423",
        "name": "Casal cívic i comunitari Vallirana",
        "address": "Av. l'Esport, 2, 08759 Vallirana, Barcelona",
        "latitude": 41.38579776,
        "longitude": 1.93324476,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 14:00 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "424",
        "name": "Casal Cívic i Comunitari Terrassa - Can boada",
        "address": "C. de Príncep de Viana, s/n",
        "latitude": 41.569095,
        "longitude": 1.9807426,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "425",
        "name": "Parc de la Riera de Gualba",
        "address": "Darrera escola CEIP Aqua Alba",
        "latitude": 41.73410504,
        "longitude": 2.50162557,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "426",
        "name": "Parc de la Torre Roja",
        "address": "Av. de la Torre Roja",
        "latitude": 41.32164616,
        "longitude": 2.02084291,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "428",
        "name": "Biblioteca municipal de Pallejà",
        "address": "Av. Prat de la Riba, 10",
        "latitude": 41.42176043,
        "longitude": 1.99673395,
        "openHours": "dl. i dc. 16:00 - 20:00 | dt. i dj. 09:30 - 14:00 i 16:00 - 20:00 | dv. 09:30 - 14:00",
        "hasWater": true
      },
      {
        "id": "430",
        "name": "Biblioteca Santiago Rusiñol",
        "address": "Pl. de l'ajuntament, 13, 08870 Sitges, Barcelona",
        "latitude": 41.2353224,
        "longitude": 1.81223368,
        "openHours": "dl. i dt. 15:30 - 20:00 | dc., dj. i dv. 10:00 - 14:00 i 15:30 - 20:00 | ds. 10:00 - 14:00 i dg. tancat || Tancat per vacances els dies 16 i 23 d'agost",
        "hasWater": true
      },
      {
        "id": "431",
        "name": "Plaça dels Nens",
        "address": "Pl. dels Nens",
        "latitude": 41.48356526,
        "longitude": 2.03096964,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "432",
        "name": "Sala El Sindicat",
        "address": "C. de Ponent, 7, 08660 Balsareny, Barcelona",
        "latitude": 41.86313179,
        "longitude": 1.87476454,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "434",
        "name": "Associació de veïnes i veïns del Clot-Camp de l'Arpa",
        "address": "C. Sibelius, 3",
        "latitude": 41.41028283,
        "longitude": 2.18595861,
        "openHours": "Juliol: dt. i dc. 10:00 - 20:00 | dj. 10:00 - 12:00 || Agost: Tancat || Setembre: dt. i dc. 18:00 - 20:00 | dj. 10:00 - 12:00",
        "hasWater": false
      },
      {
        "id": "435",
        "name": "Parc Serra Galliners",
        "address": "Pl. de Joan Santamaria",
        "latitude": 41.53546271,
        "longitude": 2.03815162,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "437",
        "name": "Centre Artesà Tradicionàrius - CAT",
        "address": "Pl. Anna Frank",
        "latitude": 41.40254796,
        "longitude": 2.15443595,
        "openHours": "Juliol i Setembre: dl. a dv. 17:00 - 21:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "439",
        "name": "Piscina municipal",
        "address": "C. de l'esport, s/n",
        "latitude": 41.32670052,
        "longitude": 1.61618937,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "440",
        "name": "Centre Vilarnau",
        "address": "Pl. Germans Segura Viudas, s/n",
        "latitude": 41.43313583,
        "longitude": 1.78205712,
        "openHours": "dl. 15:00 - 20:00 | dt. a dv. 10:00 - 13:00 - 15:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "444",
        "name": "Parc Antic camp de futbol",
        "address": "C. Matas, 29",
        "latitude": 41.47862929,
        "longitude": 2.26971542,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "446",
        "name": "El Casino",
        "address": "Pg. Pere III, 29",
        "latitude": 41.7271055,
        "longitude": 1.82340831,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "447",
        "name": "Sala polivalent",
        "address": "C. Església, 13",
        "latitude": 41.64801476,
        "longitude": 2.51005898,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "450",
        "name": "Casal Cívic i Comunitari Balsareny",
        "address": "Pl. del Rector Roc Garcia, 1",
        "latitude": 41.8632281,
        "longitude": 1.8742206,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | ds. 10:00 - 14:00 i 15:00 - 21:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "451",
        "name": "Centre Cívic - La Rambla",
        "address": "Pl. de la Vila, 9, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.53511033,
        "longitude": 2.18275469,
        "openHours": "dl. i dv. 15:00 - 20:00 | dt. a dj. 09:30 - 12:30 i 15:00 - 20:00 || Agost: dl. a dv. 09:00 - 12:00",
        "hasWater": true
      },
      {
        "id": "452",
        "name": "Centre cívic El Carme",
        "address": "C. Francesc Layret, 78",
        "latitude": 41.45207404,
        "longitude": 2.24839086,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "453",
        "name": "Centre cívic Concòrdia",
        "address": "C. de la Lusitània, 3, 08206 Sabadell, Barcelona",
        "latitude": 41.55850764,
        "longitude": 2.09448069,
        "openHours": "09:00 - 14:30 i 15:30 - 21:00",
        "hasWater": false
      },
      {
        "id": "456",
        "name": "Mercat de Bon Pastor",
        "address": "C. Sant Adrià, 154-162",
        "latitude": 41.4359824,
        "longitude": 2.20615535,
        "openHours": "Juliol i Setembre: dl., dt. i dc. 08:30 - 14:00 | dj. i dv. 08:30 - 14:00 i 17:00 - 20:00 | ds. 08:30 - 15:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "457",
        "name": "Casal de la gent gran Joan Maragall",
        "address": "C. de Joan Maragall, 38, 08870 Sitges, Barcelona",
        "latitude": 41.23745559,
        "longitude": 1.81621454,
        "openHours": "dll. a dv. 10:00 - 13:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "458",
        "name": "CEM Perill",
        "address": "C. Perill",
        "latitude": 41.39943188,
        "longitude": 2.16152168,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 22:45 | ds. 08:00 - 20:45 | dg. 08:00 - 14:45 || Setembre: dl. a dv. 07:00 - 22:45 | ds. 08:00 - 20:45 | dg. 08:00 - 20:45",
        "hasWater": false
      },
      {
        "id": "459",
        "name": "Casal d'Entitats Mas Guinardó",
        "address": "Pl. Salvador Riera, 2",
        "latitude": 41.41608397,
        "longitude": 2.17334155,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 21:30 | ds. 10:00 - 15:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "460",
        "name": "Oac Ajuntament",
        "address": "Pg. Montseny, 13",
        "latitude": 41.73218128,
        "longitude": 2.50185108,
        "openHours": "dl., dt., dc. i dv. 09:00 - 13:00 | dj. 17:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "461",
        "name": "Centre cívic Mercat Sant Joan",
        "address": "Pl. Sant Joan, 1A, 08202 Sabadell, Barcelona",
        "latitude": 41.5423363,
        "longitude": 2.1148233,
        "openHours": "09:30 - 12:45 i 16:15 - 20:00",
        "hasWater": false
      },
      {
        "id": "462",
        "name": "Parc de Josep Maria Serra i Martí",
        "address": "C. Miguel Hernández, 16",
        "latitude": 41.44277356,
        "longitude": 2.16631483,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "464",
        "name": "Casal Cívic i Comunitari l'Hospitalet de Llobregat  - la Florida",
        "address": "Av. del Masnou, 50",
        "latitude": 41.3695263,
        "longitude": 2.1051961,
        "openHours": "dl. a dv. 09:00 - 13:30 i 15:00 - 21:00 | ds. 10:00 - 14:00 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "466",
        "name": "Jardins del Mestre Lluís Millet",
        "address": "Av. Cusí Fortunet, 21",
        "latitude": 41.48309263,
        "longitude": 2.31989957,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "469",
        "name": "Mercat de Fort Pienc",
        "address": "Pl. Fort Pienc, 3",
        "latitude": 41.39590565,
        "longitude": 2.18240958,
        "openHours": "Juliol i Setembre: dt. a dj. 08:30 - 16:00 | dv. 07:00 - 19:00 | ds. 08:30 - 16:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "470",
        "name": "Parc de Can Barriga",
        "address": "Av. Martí Pujol, 410",
        "latitude": 41.45628359,
        "longitude": 2.2411956,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "474",
        "name": "Passadís central Edifici Centre",
        "address": "C. Itàlia, 50",
        "latitude": 41.48243567,
        "longitude": 2.3161181,
        "openHours": "dl. a dv. 07:30 - 21:15 | ds. 09:15 - 14:15",
        "hasWater": true
      },
      {
        "id": "475",
        "name": "Plaça de Miquel Segura",
        "address": "C. de la Verge de Montserrat, 18, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.53748684,
        "longitude": 2.17950077,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "479",
        "name": "Parc Catalunya",
        "address": "C. Prat de la Riba, 104, 08206 Sabadell, Barcelona",
        "latitude": 41.55314059,
        "longitude": 2.09383033,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "481",
        "name": "Centre cívic Can Felipa",
        "address": "Pl. Josep Maria Huertas Claveria, 1",
        "latitude": 41.40365097,
        "longitude": 2.20047811,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 14:00 i 16:00 - 22:00 | ds. 09:00 - 14:00 i 16:00 - 19:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "482",
        "name": "Font d'en Fargas",
        "address": "Pg. Font d'en Fargas, 65",
        "latitude": 41.42266833,
        "longitude": 2.16521981,
        "openHours": "Juliol i Agost: dl. a dv. 17:00 - 20:00 | ds. 17:00 - 20:00 | dg. 17:00 - 20:00 || Setembre: Tancat",
        "hasWater": true
      },
      {
        "id": "483",
        "name": "Piscina municipal",
        "address": "C. de la Piscina, s/n, 08610 Avià",
        "latitude": 42.07602112,
        "longitude": 1.82145024,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "484",
        "name": "Piscines del Centre Esportiu Municipal Can Cuyàs",
        "address": "Av. Rasos de Peguera, 242",
        "latitude": 41.45988389,
        "longitude": 2.16811514,
        "openHours": "Juliol i Agost: dl. a dv. 08:00 - 22:00 | ds. 09:00 - 14:00 | dg. 09:00 - 14:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "487",
        "name": "Plaça Fra Joan",
        "address": "Pl. Fra Joan",
        "latitude": 41.92204963,
        "longitude": 2.24915627,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "488",
        "name": "Centre Esportiu Municipal Piscines Bernat Picornell",
        "address": "Av. de l'Estadi, 30-38",
        "latitude": 41.36628776,
        "longitude": 2.15062849,
        "openHours": "dl. a dv. 09:30 - 20:30 | ds. 10:00 - 19:00 | dg. 10:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "489",
        "name": "Casal d’avis de la Fàbrica Vella-Sala polivalent Tèxtil Rase",
        "address": "C. Llinars, 61 (Pl. de les dones treballadores)",
        "latitude": 41.6381964,
        "longitude": 2.3628596,
        "openHours": "dl. a ds. 09:00 - 12:00 i 16:00 - 20:00 || Tancat del 15 al 18 d’agost",
        "hasWater": true
      },
      {
        "id": "491",
        "name": "Biblioteca Horta-Can Mariner",
        "address": "C. Vent",
        "latitude": 41.43113614,
        "longitude": 2.16075119,
        "openHours": "Juliol i Setembre: dt. i dj. 09:30 - 13:30 i 15:30 - 20:00 | dc. 09:30 - 20:00 | dl. i dv. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "492",
        "name": "Centre cívic Torreblanca",
        "address": "C. Rubió i Tuduri, 5",
        "latitude": 41.37693812,
        "longitude": 2.05953562,
        "openHours": "dl. a dv. 09:00 - 13:00 i 16:00 - 19:00 | ds. i dg. 17:30 - 20:30 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "493",
        "name": "Casal de la Gent Gran del Centre",
        "address": "C. Folch i Torres, 102",
        "latitude": 41.61225827,
        "longitude": 2.23930914,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "494",
        "name": "AVV Rambla Eixample",
        "address": "C. Mossèn Jacint Verdaguer, 30, 08640 Olesa de Montserrat, Barcelona",
        "latitude": 41.54025405,
        "longitude": 1.89550544,
        "openHours": "16:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "496",
        "name": "Plaça Josep Maria Pericas",
        "address": "Pl. Josep Maria Pericas",
        "latitude": 41.92404184,
        "longitude": 2.26141954,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "497",
        "name": "Casal Cívic i Comunitari Terrassa - Can jofresa",
        "address": "C. d'Igualada, s/n",
        "latitude": 41.5492624,
        "longitude": 1.9988615,
        "openHours": "dl., dc. i dv. 15:00 - 21:00 | dt. i dj. 09:00 - 14:00 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "498",
        "name": "Parc del Mirador del Migdia",
        "address": "Pg. del Migdia, 156-174",
        "latitude": 41.35862533,
        "longitude": 2.15930348,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "499",
        "name": "Biblioteca Pompeu Fabra",
        "address": "Pl. d'Occitania, s/n",
        "latitude": 41.53842258,
        "longitude": 2.43371181,
        "openHours": "10:00 - 13:00 i 16:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "500",
        "name": "Escola Bressol Municipal L'Esquirol",
        "address": "C. Noguera Pallaresa, 32",
        "latitude": 41.37229046,
        "longitude": 2.1391946,
        "openHours": "Juliol: Tancat | ds. 17:30 - 20:00 || Agost: Tancat || Setembre: Tancat | Fins el 14: ds. 17:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "501",
        "name": "Espai cívic El Safareig",
        "address": "Parc de Can Sunyer",
        "latitude": 41.52600937,
        "longitude": 2.23661633,
        "openHours": "17:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "502",
        "name": "Jardins de la Torre",
        "address": "Ctra. Berga, 10-12",
        "latitude": 42.11959363,
        "longitude": 2.10278121,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "503",
        "name": "Jardins de Càndida Pérez",
        "address": "C. Compte Borrell, 44",
        "latitude": 41.37768245,
        "longitude": 2.16310181,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "506",
        "name": "Plaça dels Ocells (Els Avets)",
        "address": "Pl. dels Ocells (Els Avets)",
        "latitude": 41.48448134,
        "longitude": 2.01888071,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "507",
        "name": "Centre cívic Josep M Trias i Peitx",
        "address": "C. Riera Blanca, 1-3",
        "latitude": 41.37779805,
        "longitude": 2.12173929,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 22:00 | ds. 09:00 - 14:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "509",
        "name": "Parc de les Feixetes",
        "address": "C. del Castell, 36",
        "latitude": 41.85287973,
        "longitude": 2.22579724,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "511",
        "name": "Centre Comercial Arenas de Barcelona",
        "address": "G. Via Corts Catalanes, 373-385",
        "latitude": 41.37629597,
        "longitude": 2.14930504,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": false
      },
      {
        "id": "512",
        "name": "Policia Local",
        "address": "C. Amadeu Paltor, 28",
        "latitude": 41.5440585,
        "longitude": 1.88560547,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "514",
        "name": "Casal Cívic i Comunitari Sant Adrià de Besòs - Besós",
        "address": "C. de Jaume Huguet, 2",
        "latitude": 41.4198245,
        "longitude": 2.2108175,
        "openHours": "dl. a dv. 09:00 - 13:30 i 15:00 - 21:00 | ds. 10:00 - 13:30 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "515",
        "name": "Petit Casal",
        "address": "Pg. de l'església, 1",
        "latitude": 41.33108106,
        "longitude": 1.92219737,
        "openHours": "dl. a dv. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "517",
        "name": "Biblioteca municipal Vilanova del Camí",
        "address": "C. de la Verge de Núria, 1, 08788 Vilanova del Camí, Barcelona",
        "latitude": 41.57630165,
        "longitude": 1.63651848,
        "openHours": "8:00 - 14:00 i 15:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "518",
        "name": "Parc de Can Santinyà",
        "address": "C. Mas el Grau, s/n",
        "latitude": 41.5916589,
        "longitude": 2.58687325,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "519",
        "name": "Piscina municipal",
        "address": "Ctra. Vilaseca",
        "latitude": 42.06154382,
        "longitude": 2.2627802,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "520",
        "name": "Casal Cívic i Comunitari el Prat de Llobregat - Delta",
        "address": "C. del Riu Llobregat, 94",
        "latitude": 41.3164229,
        "longitude": 2.0856243,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 13:30 i 15:00 - 21:00 | dg. 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "521",
        "name": "Biblioteca Lolita Mila",
        "address": "C. del Dr. Santiago Tiffon, 21",
        "latitude": 41.52936272,
        "longitude": 2.24127802,
        "openHours": "dl. a dv. 15:30 - 20:00 | dc. 10:00 - 13:30 || Tancat del 31 de juliol al 30 d’agost",
        "hasWater": true
      },
      {
        "id": "525",
        "name": "Biblioteca Font i Daniel",
        "address": "C. Clòsens, 65",
        "latitude": 41.57455747,
        "longitude": 2.48118366,
        "openHours": "09:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "528",
        "name": "Piscina de can Camp",
        "address": "C. La Vinya, s/n",
        "latitude": 41.66166101,
        "longitude": 2.25674552,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "530",
        "name": "CCC Sabadell-Roureda",
        "address": "C. de Costabona, 25, 08207 Sabadell, Barcelona",
        "latitude": 41.57037116,
        "longitude": 2.08183308,
        "openHours": "09:00 - 13:30 i 15:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "531",
        "name": "Parc del Pi Gros",
        "address": "Parc del Pi Gros, s/n, 08620 Sant Vicenç dels Horts",
        "latitude": 41.39613714,
        "longitude": 1.99949265,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "532",
        "name": "Bosc de Vilardell",
        "address": "Camí dels Monjos, 1",
        "latitude": 41.55778472,
        "longitude": 2.04015536,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "533",
        "name": "Jardins de Paula Montal",
        "address": "Viladomat 149-151",
        "latitude": 41.38142264,
        "longitude": 2.15406874,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "536",
        "name": "Casal cívic Creu Barbera",
        "address": "pl. de Castelao, 1",
        "latitude": 41.52625298,
        "longitude": 2.11846501,
        "openHours": "10:00 - 13:30",
        "hasWater": false
      },
      {
        "id": "539",
        "name": "Casal de gent gran Parc Sandaru",
        "address": "C. Buenaventura Muñoz, 21",
        "latitude": 41.39168267,
        "longitude": 2.18457384,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:30 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "540",
        "name": "Parc de la Solidaritat",
        "address": "Parc de la Solidaritat",
        "latitude": 41.3223071,
        "longitude": 2.08461192,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "542",
        "name": "Jardins Tete Montoliu",
        "address": "Sepúlveda, 88",
        "latitude": 41.37870911,
        "longitude": 2.15761077,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "543",
        "name": "Cuap  La Solana",
        "address": "C. Felip Neri, 18",
        "latitude": 41.44964343,
        "longitude": 1.97597054,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "544",
        "name": "Casal gent gran Ca n'Oms",
        "address": "C. Ponent, 14, 08150 Parets del Vallès",
        "latitude": 41.57597025,
        "longitude": 2.2310796,
        "openHours": "10:00 - 13:00 i 15:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "546",
        "name": "Espai central de Joves",
        "address": "Av. Parellada, 6-8",
        "latitude": 41.38694871,
        "longitude": 1.93269379,
        "openHours": "dl. a dv. 16:00 - 21:00 | ds. alterns",
        "hasWater": true
      },
      {
        "id": "547",
        "name": "Parc Can Serra",
        "address": "Parc Can Serra",
        "latitude": 41.5130892,
        "longitude": 2.12600158,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "548",
        "name": "Centre social",
        "address": "Av. Mare de Déu de Montserrat, 29 (planta superior, sala 2)",
        "latitude": 41.452391,
        "longitude": 1.898324,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "551",
        "name": "Plaça Can Tusell",
        "address": "Pl. Can Tusell",
        "latitude": 41.58192762,
        "longitude": 2.01832935,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "553",
        "name": "Casal d'avis",
        "address": "Pl. Bosch i Jover, 1",
        "latitude": 41.81560499,
        "longitude": 2.23600851,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "554",
        "name": "Parròquia de Sant Miquel del Port",
        "address": "C. Sant Miquel, 39",
        "latitude": 41.38000868,
        "longitude": 2.1885708,
        "openHours": "dl. a dv. 09:45 - 13:00 | ds. 09:45 - 13:00 | dg. 09:45 - 13:00",
        "hasWater": false
      },
      {
        "id": "555",
        "name": "Casal de la Plaça (ASVAT)",
        "address": "Pl. Fra Bernadí, 4",
        "latitude": 42.00077908,
        "longitude": 2.28365376,
        "openHours": "Matí: dl. a dv. 08:00 - 13:00 i ds. 09:00 - 13:00 | Tarda: dl. a ds. 14:00 - 20:00 || Tancat les tardes del 14 al 20 d’agost",
        "hasWater": true
      },
      {
        "id": "557",
        "name": "Cal Salvador",
        "address": "C. Major, 37",
        "latitude": 41.760466,
        "longitude": 2.149922,
        "openHours": "10:00 - 13:30",
        "hasWater": true
      },
      {
        "id": "558",
        "name": "Casal joves Vallirana",
        "address": "C. Major, 616, 08759 Vallirana, Barcelona",
        "latitude": 41.38263877,
        "longitude": 1.92605336,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "559",
        "name": "Parc de Ca n’Alzamora",
        "address": "Parc de Ca n’Alzamora",
        "latitude": 41.47846908,
        "longitude": 2.03507911,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "560",
        "name": "La Font Gran",
        "address": "C. de la Font, s/n",
        "latitude": 41.87721816,
        "longitude": 2.28676898,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "563",
        "name": "Centre cívic Sant Martí",
        "address": "C. Selva de Mar, 215",
        "latitude": 41.41661268,
        "longitude": 2.19857651,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 14:00 i 16:00 - 22:00 | ds. 09:00 - 14:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "564",
        "name": "Jardins Jaume Perich",
        "address": "G. Via de les Corts Catalanes, 659",
        "latitude": 41.39413505,
        "longitude": 2.17312702,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "565",
        "name": "Parc Can Buxeres",
        "address": "Ctra. Esplugues, 1",
        "latitude": 41.36511971,
        "longitude": 2.09579075,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "568",
        "name": "Parc de Sant Jordi",
        "address": "Pl. de Josep Freixa i Argemí, 11",
        "latitude": 41.56322507,
        "longitude": 2.00386523,
        "openHours": "08:00 - 00:00",
        "hasWater": true
      },
      {
        "id": "570",
        "name": "Piscina municipal d'Aiguafreda",
        "address": "C. Nostra Senyora de Núria, s/n",
        "latitude": 41.7704127,
        "longitude": 2.25046554,
        "openHours": "11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "571",
        "name": "Parc de la Fontsanta",
        "address": "C. de la Fontsanta, s/n",
        "latitude": 41.37101876,
        "longitude": 2.07118822,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "572",
        "name": "Piscina municipal",
        "address": "Av. Josep Tarradellas, s/n",
        "latitude": 41.41547666,
        "longitude": 1.923214,
        "openHours": "10:30 a 20:00",
        "hasWater": false
      },
      {
        "id": "573",
        "name": "Centre cívic Besós i Maresme",
        "address": "Rbla. de Prim, 87-89",
        "latitude": 41.41634099,
        "longitude": 2.21149739,
        "openHours": "Juliol: dl. a dv. 09:00 - 14:00 i 16:00 - 20:00 | ds. 10:00 - 14:00 || Agost: dl. a dv. 09:00 - 14:00 i 15:00 - 20:00 || Setembre: dl. a dv. 08:00 - 14:00 i 16:00 - 20:00 | ds. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "574",
        "name": "Biblioteca Can Rajoler",
        "address": "C. Travessera, 1, 08150 Parets del Vallès",
        "latitude": 41.57246353,
        "longitude": 2.23404862,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "575",
        "name": "Fundació Miquel Martí I Pol",
        "address": "C. costa del Ter, 13",
        "latitude": 41.9773801,
        "longitude": 2.307016,
        "openHours": "dll. a dv. 10:00 - 13:30 | Vacances del 12 al 16 d’agost",
        "hasWater": true
      },
      {
        "id": "576",
        "name": "Centre cívic La Sedeta",
        "address": "C. Sicília, 321",
        "latitude": 41.40557652,
        "longitude": 2.16768782,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 22:00 | ds. 10:00 - 14:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "577",
        "name": "Biblioteca Canyelles",
        "address": "Rda. Guineueta Vella, 34",
        "latitude": 41.4438042,
        "longitude": 2.16433965,
        "openHours": "Juliol i Setembre: dt. 09:30 - 13:30 i 15:00 - 20:00 | dl., dc., dj. i dv. 15:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "578",
        "name": "Piscina municipal Solanes",
        "address": "C. Muntanya Solanes, s/n",
        "latitude": 41.68439546,
        "longitude": 2.15096336,
        "openHours": "10:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "580",
        "name": "Biblioteca Ateneu Les Bases",
        "address": "C. Cintaires, 30-32",
        "latitude": 41.73515831,
        "longitude": 1.83008622,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "581",
        "name": "CEM Mundet",
        "address": "Olympe de Gouges, s/n",
        "latitude": 41.43575517,
        "longitude": 2.14715788,
        "openHours": "Juliol i Setembre: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:00 | dg. 09:00 - 13:30 || Agost: dl. a dv. 09:00 - 20:00 | ds. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "582",
        "name": "Piscines del Centre Esportiu Municipal Perill",
        "address": "C. Perill, 16-22",
        "latitude": 41.3994032,
        "longitude": 2.16150615,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 22:45 | ds. 08:00 - 20:45 | dg. 08:00 - 14:45 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "583",
        "name": "La Bassa Gran",
        "address": "C. de la Bassa Gran, s/n",
        "latitude": 41.470025,
        "longitude": 1.824378,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "584",
        "name": "Casal barri Can Baró-Pirineu",
        "address": "Josep Serrano, 59-71",
        "latitude": 41.4176133,
        "longitude": 2.16222584,
        "openHours": "Juliol i Setembre: dl. a dv. 16:30 - 22:15 | ds. Indefinit || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "585",
        "name": "Hall CCCB",
        "address": "C. de Montalegre, 5",
        "latitude": 41.38374067,
        "longitude": 2.1668637,
        "openHours": "Agost i Setembre: dl. a dv. 09:00 - 21:00 | ds. 09:00 - 21:00 | dg. 09:00 - 21:00 || Juliol: Indefinit",
        "hasWater": false
      },
      {
        "id": "587",
        "name": "Piscines del Centre Esportiu Municipal Claror",
        "address": "C. Sardenya, 333",
        "latitude": 41.40464414,
        "longitude": 2.17145689,
        "openHours": "Juliol: dl. a dv. 07:00 - 23:00 | ds. 08:30 - 15:00 i 17:00 - 20:30 | dg. 09:00 - 15:30 || Agost: dl. a dv. 07:00 - 23:00 | ds. 09:00 - 15:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "588",
        "name": "Jardins de Piscines i Esports",
        "address": "C. del Doctor Fleming, 8",
        "latitude": 41.39359774,
        "longitude": 2.13697577,
        "openHours": "dl. a dv. 10:00 - 21:00 | ds. 10:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "589",
        "name": "Casal de la gent gran de l'Espirall",
        "address": "C. Gelida, 15",
        "latitude": 41.35388863,
        "longitude": 1.70161546,
        "openHours": "10:00 - 13:30 i 15:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "591",
        "name": "Camins saludables de la Zona esportiva de Can Massuet del Far",
        "address": "Zona esportiva de Can Massuet del Far",
        "latitude": 41.61986942,
        "longitude": 2.42754294,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "594",
        "name": "Rambleta de Joan Miró (zona de til·lers)",
        "address": "Rblt. de Joan Miró, 6",
        "latitude": 41.48625451,
        "longitude": 2.03065831,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "599",
        "name": "Biblioteca Sant Pau - Santa Creu",
        "address": "Carme, 47",
        "latitude": 41.38049457,
        "longitude": 2.17035293,
        "openHours": "Juliol i Setembre: dt. i dj. 09:30 - 13:30 | dl., dt., dc., dj. i dv. 15:00 - 20:00 || Agost: dt. i dj. 09:30 - 13:30 | dl., dt., dc., dj. i dv. 15:00 - 20:00 | Tancat de l'1 al 18 d'agost",
        "hasWater": false
      },
      {
        "id": "600",
        "name": "Piscines del Centre Esportiu Municipal l'Espanya Industrial",
        "address": "Parc de l'Espanya Industrial, s/n",
        "latitude": 41.37741039,
        "longitude": 2.14191993,
        "openHours": "Juliol i Agost: dl. a dv. 06:00 - 23:00 | ds. 08:00-21:00 | dg. 08:00 - 14:30 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "601",
        "name": "Parc Esportiu Can Dragó",
        "address": "C. Rosselló i Porcel, 7",
        "latitude": 41.43706358,
        "longitude": 2.18297702,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "602",
        "name": "Parc del Castell de l'Oreneta",
        "address": "C. Montevideo, 45",
        "latitude": 41.39956717,
        "longitude": 2.11099114,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "604",
        "name": "Biblioteca Districte 3",
        "address": "C. del Germà Joaquim, 66",
        "latitude": 41.55591253,
        "longitude": 2.02046857,
        "openHours": "dl., dc. i dv. 16:00 - 20:00 | dt. i dj. 09:30 - 13:30 i 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "605",
        "name": "Residència Rubí",
        "address": "C. de Lepant 31, 08191 Rubí",
        "latitude": 41.49994462,
        "longitude": 2.03477207,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "606",
        "name": "Piscina Can Llobet",
        "address": "C. Doctor Moragas, 268",
        "latitude": 41.5194958,
        "longitude": 2.12301052,
        "openHours": "NA",
        "hasWater": true
      },
      {
        "id": "607",
        "name": "Parc de la Ribera",
        "address": "C. de les Minetes, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.53307953,
        "longitude": 2.18942306,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "608",
        "name": "Biblioteca Gòtic-Andreu Nin",
        "address": "La Rambla, 30-32",
        "latitude": 41.37849,
        "longitude": 2.17606486,
        "openHours": "Juliol i Setembre: dt., dc. i dv. 09:30 - 13:30 i 15:30 - 20:00 | dl., i dj. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "609",
        "name": "Casal de gent gran La Palmera",
        "address": "C. Olesa, 41-43",
        "latitude": 41.42272739,
        "longitude": 2.18501489,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:00 i 16:00 - 19:30 | ds. 10:00 - 13:00 i 16:00 - 19:30 || Agost: dl. a dv. 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "610",
        "name": "Centre cívic Sant Jordi - Ribera Baixa",
        "address": "C. de Dolores Ibárruri, 45",
        "latitude": 41.31988721,
        "longitude": 2.08625683,
        "openHours": "dl. a dv. 09:00 - 14:00 i 15:00 - 21:00 || Tancat del 5 al 25 d'agost",
        "hasWater": true
      },
      {
        "id": "612",
        "name": "Casal de gent gran Can Novell",
        "address": "C. Caballero, 29",
        "latitude": 41.38232653,
        "longitude": 2.13414109,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:00 i 16:00 - 19:30 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "613",
        "name": "Casa de la Vila",
        "address": "C. Prat de la Riba, 1",
        "latitude": 41.47919247,
        "longitude": 2.31914488,
        "openHours": "dl., dt., dc. i dv. 08:30 - 14:00 | dj. 08:30 - 14:00 i 16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "614",
        "name": "Pati de les Dones CCCB",
        "address": "C. de Montalegre, 5",
        "latitude": 41.38390444,
        "longitude": 2.16676413,
        "openHours": "Agost i Setembre: dl. a dv. 09:00 - 21:00 | ds. 09:00 - 21:00 | dg. 09:00 - 21:00 || Juliol: Indefinit",
        "hasWater": false
      },
      {
        "id": "615",
        "name": "Casal de gent gran Can Mandri",
        "address": "C. Ametllers, 12",
        "latitude": 41.48752348,
        "longitude": 2.30777747,
        "openHours": "dl. a ds. 10:00 - 13:00 i 17:00 - 20:00 | dg. 18:00 - 21:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "616",
        "name": "Escola Bressol Municipal Canigó",
        "address": "C. Àngels, 7",
        "latitude": 41.38252085,
        "longitude": 2.16774979,
        "openHours": "Juliol i Agost: Tancat | ds. 10:30 - 13:00 || Setembre: Tancat | Fins el 14: ds. 10:30 - 13:00",
        "hasWater": true
      },
      {
        "id": "619",
        "name": "Parc del Blanqueig",
        "address": "Parc del Blanqueig",
        "latitude": 41.92312034,
        "longitude": 2.24838704,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "620",
        "name": "Casal Cívic i Comunitari Vic",
        "address": "Rbla. de l'Hospital, 15",
        "latitude": 41.9289008,
        "longitude": 2.1082935,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "621",
        "name": "Piscina municipal de Mura",
        "address": "Ctra. de Rocafort, s/n, 08278 Mura",
        "latitude": 41.70271638,
        "longitude": 1.97277463,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "623",
        "name": "Edifici El Mirador",
        "address": "Pl. Mirador, s/n",
        "latitude": 41.61646793,
        "longitude": 2.08725318,
        "openHours": "08:30 - 14:30",
        "hasWater": true
      },
      {
        "id": "624",
        "name": "Museu d'Història de Barcelona - Pati de Padellàs",
        "address": "C. Veguer, 2-4",
        "latitude": 41.38379803,
        "longitude": 2.17775106,
        "openHours": "Juliol i Agost: dt. a dg. 10:00 - 19:00 || Setembre: dt. a dg. 11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "625",
        "name": "Piscina del Centre Esportiu Municipal La Verneda",
        "address": "C. Binèfar, 10-14",
        "latitude": 41.42513124,
        "longitude": 2.20436674,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 22:30 | ds. 07:00 - 19:00 | dg. 08:00 - 15:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "626",
        "name": "Biblioteca Rector Gabriel Ferraté (UPC)",
        "address": "C. Jordi Girona, 1-3",
        "latitude": 41.38771122,
        "longitude": 2.11262434,
        "openHours": "Juliol: dl. a dv. 09:00 - 14:30 || Agost: dl. a dv. 09:00 - 14:30 | del 7 al 27 d'agost || Setembre: Dia 1: dl. a dv. 09:00 - 14:30 | Del 4-8: dl. a dv. 09:00 - 20:00 | Després: dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "628",
        "name": "Biblioteca Vila de Gràcia",
        "address": "Torrent de l’Olla, 104",
        "latitude": 41.4014985,
        "longitude": 2.15823157,
        "openHours": "dt. i dv. 09:30 - 13:30 i 15:00 - 20:00 | dc. 09:30 - 20:00 | dl. i dj. 15:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "629",
        "name": "Casal de gent gran Basconia",
        "address": "C. Segadors, 2",
        "latitude": 41.43601406,
        "longitude": 2.18702116,
        "openHours": "Juliol i Agost: Tancat || Setembre: dl. a dv. 09:30 - 13:00 i 16:00 - 19:30 | ds. 10:00 - 13:00 i 16:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "630",
        "name": "Oficina d'Atenció Econòmica (OAE)",
        "address": "Pl. Major, 17",
        "latitude": 41.72389101,
        "longitude": 1.82653503,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "633",
        "name": "Casal Cívic i Comunitari Sabadell - Torre Romeu",
        "address": "C. d'Anoia, s/n",
        "latitude": 41.551043,
        "longitude": 2.1230097,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "635",
        "name": "Alberg municipal",
        "address": "Pg. del Vint-i-dos de Juliol, 216",
        "latitude": 41.57000174,
        "longitude": 2.00744363,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "636",
        "name": "Torre Jussana- Serveis per a associacions",
        "address": "Av. Cardenal Vidal i Barraquer, 30",
        "latitude": 41.42946061,
        "longitude": 2.1519214,
        "openHours": "Juliol: dl. a dj. 09:00 - 20:00 | dv. 09:00 - 18:00 | ds. Indefinit | dg. Indefinit || Agost: dl. a dv. 09:00 - 15:00 | Tancat fins l'última d'agost || Setembre: dl. a dj. 09:00 - 20:00 | dv. 09:00 - 18:00  | ds. Indefinit",
        "hasWater": true
      },
      {
        "id": "637",
        "name": "Biblioteca Les Corts-Miquel Llongueras",
        "address": "Trav. de les Corts, 58",
        "latitude": 41.3780061,
        "longitude": 2.12184257,
        "openHours": "Juliol i Setembre: dl. i dc. 15:30 - 20:00 | dt. i dv. 09:30 - 13:30 i 15:30 - 20:00 | dj. 09:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "639",
        "name": "Bar Can Codina",
        "address": "Ctra. de Manresa, 2",
        "latitude": 41.84947959,
        "longitude": 2.22772867,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "640",
        "name": "Centre cívic Jardins de la Pau",
        "address": "Jdins. de la Pau, s/n",
        "latitude": 41.32242009,
        "longitude": 2.09888364,
        "openHours": "dl. a dv. 10:00 - 14:00 i 16:00 - 20:00 || Tancat del 5 al 25 d'agost",
        "hasWater": false
      },
      {
        "id": "644",
        "name": "Casal de barri La Llacuna",
        "address": "C. Bolívia, 49",
        "latitude": 41.40284978,
        "longitude": 2.1906642,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 14:00 i 16:30 - 20:30 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "648",
        "name": "Casa de la vila",
        "address": "Pl. de Pere Aguilera, 1, 08191 Rubí",
        "latitude": 41.49397012,
        "longitude": 2.0311326,
        "openHours": "dl. a dj. 08:00 - 20:00 | dv. 08:00 - 19:00 || Agost: 08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "649",
        "name": "Coworking de Montclar",
        "address": "Casa de la Vila, s/n",
        "latitude": 42.01823774,
        "longitude": 1.76512402,
        "openHours": "dl. de 08:00 - 15:00 | dc. de 08:00 - 15:00 i 16:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "651",
        "name": "Biblioteca Jordi Rubio i Balaguer",
        "address": "C. Baldiri Aleu, 6-8",
        "latitude": 41.34072627,
        "longitude": 2.03585313,
        "openHours": "Juliol i agost: dl. a dj. 15:00 - 21:00 | dv. 09:00 - 15:00 || Setembre: dl. 15:00 - 21:00 | dt. a dv. 09:00 - 21:00 | ds. 09:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "653",
        "name": "Cal Rapissa - Servei de Promoció Econòmica",
        "address": "C. Ample, 25, 08640 Olesa de Montserrat, Barcelona",
        "latitude": 41.54556986,
        "longitude": 1.89436002,
        "openHours": "Juny: dl. a dj. 10:00 - 13:30 | dt. 16:00 - 18:00 || Juliol i agost: dl. a dv. 10:00 - 13:30",
        "hasWater": true
      },
      {
        "id": "654",
        "name": "Centre cívic de Fàtima",
        "address": "Av. Nostra Sra. de la Pietat, 42",
        "latitude": 41.58618081,
        "longitude": 1.6050156,
        "openHours": "09:00 - 14:00 i 16:00 - 20:00 (no tanca al migdia en cas d'onada de calor) || Agost: 12:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "655",
        "name": "Biblioteca de l'Escola Politècnica Superior d'Edificació de Barcelona (UPC)",
        "address": "Av. Doctor Marañón, 44-50",
        "latitude": 41.38374889,
        "longitude": 2.11274998,
        "openHours": "Juliol: dl. a dv. 08:30 - 14:00 || Agost: Tancat || Setembre: Del 1-6: dl. a dv. 08:30 - 14:00 | Després: dl. a dv. 08:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "656",
        "name": "Jardins de la Blava",
        "address": "Jardins de la Blava",
        "latitude": 41.97779196,
        "longitude": 2.30782905,
        "openHours": "09:00 - tancament de la Guingueta",
        "hasWater": true
      },
      {
        "id": "659",
        "name": "Piscines del Centre Esportiu Municipal Horta",
        "address": "C. Feliu i Codina, 27",
        "latitude": 41.43358575,
        "longitude": 2.16109427,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:00 | dg. 09:00  - 14:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "662",
        "name": "Torrent de Can Matalí",
        "address": "Torrent de Can Matalí",
        "latitude": 41.52936267,
        "longitude": 1.99940455,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "664",
        "name": "Local social Barri Pla De Cavalls",
        "address": "C. de l'esport, s/n",
        "latitude": 41.363759,
        "longitude": 1.64960678,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "665",
        "name": "Casal Cívic i Comunitari Sabadell - Creu Alta",
        "address": "C. de Castellar del Vallès, 224",
        "latitude": 41.5608069,
        "longitude": 2.0977664,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "668",
        "name": "Museu Etnològic",
        "address": "Pg. Santa Madrona, s/n",
        "latitude": 41.36887168,
        "longitude": 2.15616639,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "669",
        "name": "Centre cívic Bon Pastor",
        "address": "Pl. Robert Gerhard, 3",
        "latitude": 41.43479887,
        "longitude": 2.2047927,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 14:30 i 16:00 - 21:30 | ds. 10:00 - 14:00 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "670",
        "name": "Centre cívic \"La Fonteta\"",
        "address": "Pl. Josep Umbert Rosàs, s/n",
        "latitude": 41.68799414,
        "longitude": 2.1626238,
        "openHours": "17:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "671",
        "name": "Biblioteca El Carmel - Juan Marsé",
        "address": "Murtra, 135-145",
        "latitude": 41.42102817,
        "longitude": 2.15511579,
        "openHours": "Juliol i Setembre: dl., dt., dc. i dj. 09:30 - 13:30 i 15:30 - 20:00 | dv. 09:30 - 20:00 | ds. 10:00 - 14:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "673",
        "name": "Park Güell",
        "address": "C. Olot, 7",
        "latitude": 41.41464765,
        "longitude": 2.15270522,
        "openHours": "dl. a dv. 10:00 - 21:00 | ds. 10:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "674",
        "name": "Bilblioteca Can Baratau",
        "address": "C. Lola Anglada, 10",
        "latitude": 41.48221565,
        "longitude": 2.26924455,
        "openHours": "Juny i juliol: dl., dc., dj. i dv. 15:30 - 20:00 | dt. 10:00 - 14:00 i 15:30-20:00 || Agost tancat || Setembre: dl., dc., dj. i dv. 15:30 - 20:00 | dt. 10:00 - 14:00 i 15:30-20:00 | ds. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "678",
        "name": "Jardins de Poblenou",
        "address": "Av. Litoral, 59-71",
        "latitude": 41.39730463,
        "longitude": 2.20743899,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "681",
        "name": "Centre cultural Joana Raspall",
        "address": "C. Generalitat, 47",
        "latitude": 41.46847852,
        "longitude": 1.82239988,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "682",
        "name": "Local social Ateneu Gumersind Bisbal",
        "address": "Av. Catalunya, 9",
        "latitude": 41.5547269,
        "longitude": 1.67565079,
        "openHours": "10:00 - 12:00 i 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "683",
        "name": "CEM Bac de Roda",
        "address": "Rbla. Guipúscoa, 23-25",
        "latitude": 41.41444838,
        "longitude": 2.19406512,
        "openHours": "dl. a dv. 06:30 - 23:30 | ds. 08:00 - 21:00 | dg. 09:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "684",
        "name": "Pla del Molinot",
        "address": "Pla del Molinot",
        "latitude": 41.60119049,
        "longitude": 2.44875576,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "685",
        "name": "Plaça de Ca n'Anglada",
        "address": "Pl. de Ca n'Anglada",
        "latitude": 41.5640938,
        "longitude": 2.0301652,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "687",
        "name": "Casal Cívic i Comunitari Esplugues de Llobregat - Can vidalet",
        "address": "Pl. Blas Infante, s/n",
        "latitude": 41.3732072,
        "longitude": 2.0963518,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 14:00 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "688",
        "name": "Parc de Nova LLoreda",
        "address": "Rbla. Sant Joan",
        "latitude": 41.44995242,
        "longitude": 2.23167362,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "689",
        "name": "Centre cívic - Mas Costa",
        "address": "Pg. de Can Taió, 83, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.52226666,
        "longitude": 2.18232824,
        "openHours": "dl. 15:00 - 22:00 | dt. a dv. 17:00 - 21:00 || Juliol i agost tancat",
        "hasWater": true
      },
      {
        "id": "691",
        "name": "Parc del Centre cívic de la Florida",
        "address": "Av. Set, 20, 08130 La Florida",
        "latitude": 41.51960611,
        "longitude": 2.1904094,
        "openHours": "dl. a dv. 15:00 - 22:00 || Juliol: dl. a dj. 15:00 - 22:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "692",
        "name": "Basílica de Sant Josep Oriol",
        "address": "Diputació, 149",
        "latitude": 41.38361034,
        "longitude": 2.15784041,
        "openHours": "dl. a dv. 17:00 - 20:45 | ds. 17:00 - 20:45 | dg. 17:30 - 20:45",
        "hasWater": false
      },
      {
        "id": "694",
        "name": "Jardí Torre de les Aigües",
        "address": "C. Roger de Llúria, 56",
        "latitude": 41.39330918,
        "longitude": 2.16963855,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "696",
        "name": "Escola Poeta Foix",
        "address": "C. Balmes, 298 (entrada C. de Sant Guillem, 7)",
        "latitude": 41.40228,
        "longitude": 2.14584071,
        "openHours": "Juliol i Setembre: Tancat || Agost: dl. a dv. 17:30 - 20:30 | ds. 17:30 - 20:30 | dg. 17:30 - 20:30",
        "hasWater": true
      },
      {
        "id": "697",
        "name": "Parc Torrent Ballester",
        "address": "Av. Josep Tarradellas",
        "latitude": 41.31638362,
        "longitude": 2.0115691,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "699",
        "name": "Casal de la gent gran Del Parc",
        "address": "Av. Corregiment de Mataró, 28",
        "latitude": 41.54541559,
        "longitude": 2.44022183,
        "openHours": "10:00 - 13:00 i 16:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "702",
        "name": "Centre cívic Tomasa Cuevas - Les Corts",
        "address": "C. Dolors Masferrer i Bosch, 33-35",
        "latitude": 41.38481836,
        "longitude": 2.1283421,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 14:00 i 16:00 - 21:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "703",
        "name": "Casal Cívic i Comunitari Barcelona - Horta",
        "address": "C. de Tolrà, 13-21, baixos",
        "latitude": 41.4266319,
        "longitude": 2.1386728,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "705",
        "name": "Centre cívic Casa Golferichs",
        "address": "G. Via Corts Catalanes, 491",
        "latitude": 41.38084895,
        "longitude": 2.15640743,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 20:30 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "706",
        "name": "Casal de gent gran Pubilla Cases",
        "address": "C. d'Amadeu Vives, 1",
        "latitude": 41.37376959,
        "longitude": 2.10468681,
        "openHours": "10:00 - 13:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "707",
        "name": "Antigues Escoles Fabra",
        "address": "Av. Ferran Fabra, 1",
        "latitude": 41.49296351,
        "longitude": 2.29552972,
        "openHours": "Juliol: dl. a dv. 17:00 - 20:00 | ds. i dg. 09:00 - 20:00 || Agost: 09:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "708",
        "name": "Centre cívic Montserrat Roig",
        "address": "Av. de Barcelona, 180",
        "latitude": 41.56455743,
        "longitude": 2.02732144,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00- 14:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "709",
        "name": "Casal cívic de la Gent Gran",
        "address": "C. Ramon d'Abadal, s/n, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.53145403,
        "longitude": 2.18351655,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. i dg. 16:00 - 21:00 || Tancat del 1 al 27 d'agost",
        "hasWater": true
      },
      {
        "id": "711",
        "name": "Parc de Caramar",
        "address": "C. Joan Miro, s/n",
        "latitude": 41.48248634,
        "longitude": 2.32051897,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "713",
        "name": "Casal de gent gran Carlit",
        "address": "Roger de Flor, 162",
        "latitude": 41.39731167,
        "longitude": 2.17474938,
        "openHours": "Juliol i Setembre: dl. a dv. 09:15 - 13:15 i 16:30 - 19:30 || Agost: dl. a dv. 16:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "714",
        "name": "Piscina municipal",
        "address": "C. de Vallirana, s/n, 08859 Begues",
        "latitude": 41.33797683,
        "longitude": 1.92030428,
        "openHours": "10:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "715",
        "name": "Piscina municipal del Centre Esportiu de Dosrius",
        "address": "C. de Can Batlle, 2",
        "latitude": 41.59763299,
        "longitude": 2.41174605,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "716",
        "name": "Espai Joan Font",
        "address": "Camí Sant Joan de Fabregues, 1 bis",
        "latitude": 42.02530798,
        "longitude": 2.46492864,
        "openHours": "11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "717",
        "name": "Casal de la gent gran del Tívoli",
        "address": "C. Parlament, 14",
        "latitude": 41.34292081,
        "longitude": 1.69773431,
        "openHours": "10:00 - 13:30 i 15:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "719",
        "name": "Sala Polivalent Montbau",
        "address": "C. Domènech i Montaner, 3",
        "latitude": 41.42957741,
        "longitude": 2.14250143,
        "openHours": "Juliol i Setembre: dl. a dv. 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "722",
        "name": "Museu de Ciències Naturals de Barcelona - Museu Blau",
        "address": "Pl. Leonardo da Vinci, 4-5",
        "latitude": 41.41078334,
        "longitude": 2.2204808,
        "openHours": "dt. a ds. 11:00 - 19:00 | dg. 10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "723",
        "name": "Punt jove",
        "address": "C. Major",
        "latitude": 42.06280646,
        "longitude": 2.27410373,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "724",
        "name": "Biblioteca Zona Nord",
        "address": "Vallcivera, 3 bis",
        "latitude": 41.46126801,
        "longitude": 2.17989255,
        "openHours": "Juliol i Setembre: dt., dj. i dv. 09:30 - 13:30 i 15:30 - 20:00 | dl. i dc. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "726",
        "name": "Jardins de Can Malet",
        "address": "Ptge. Maria Rossell, 9",
        "latitude": 41.47959277,
        "longitude": 2.31943078,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "727",
        "name": "Escola Bressol Municipal Ralet",
        "address": "C. Joaquim valls, 10",
        "latitude": 41.44254832,
        "longitude": 2.18290154,
        "openHours": "Juliol i Agost: Tancat | ds. 10:30 - 13:00 || Setembre: Tancat | Fins el 14: ds. 10:30 - 13:00",
        "hasWater": true
      },
      {
        "id": "729",
        "name": "Jardí Arquitecte Coll i Bacardí",
        "address": "C. de Calderón de la Barca, 24",
        "latitude": 41.55603479,
        "longitude": 1.99696134,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "730",
        "name": "Biblioteca Montserrat Abelló",
        "address": "Comtes de Bell-lloc, 192-200",
        "latitude": 41.38370607,
        "longitude": 2.13528529,
        "openHours": "dl., dj. i dv. 09:30 - 13:30 i 15:30 - 20:30 | dt. i dc. 09:30 - 20:30 | Sala d'estudi: dl. a dj. 20:30 - 00:00 | ds. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "732",
        "name": "Parc de la Pesseta",
        "address": "C. setze, 08130 La Florida - Santa Perpètua de Mogoda",
        "latitude": 41.52274541,
        "longitude": 2.18793778,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "733",
        "name": "Biblioteca Central",
        "address": "Jardí Can Sisteré, s/n, 08921 Santa Coloma de Gramenet, Barcelona",
        "latitude": 41.45296151,
        "longitude": 2.20771378,
        "openHours": "10:00 - 14:00 i 15:30 - 20:30",
        "hasWater": true
      },
      {
        "id": "734",
        "name": "Casal de gent gran Sant Ramon",
        "address": "C. Cardenal Reig, 11",
        "latitude": 41.37750089,
        "longitude": 2.1135639,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:00 i 16:00 - 19:30 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "735",
        "name": "Casal Cívic i Comunitari Manresa - el Castell",
        "address": "C. de Circumval·lació, 60",
        "latitude": 41.7302173,
        "longitude": 1.8241549,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "736",
        "name": "CRAI Biblioteca de Ciències de la Terra (UB)",
        "address": "C. Martí i Franquès, s/n",
        "latitude": 41.38426741,
        "longitude": 2.1189979,
        "openHours": "Juliol i Setembre: dl. a dv. 08:00 - 20:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "737",
        "name": "La Fàbrica del Sol",
        "address": "Salvat Papasseit, s/n",
        "latitude": 41.3821917,
        "longitude": 2.19175815,
        "openHours": "Juliol i Setembre: dl. a dj. 09:00 - 18:30 | dv. 09:00 - 15:00 || Agost: dl. a dv. 09:00 - 15:00 | Tancat del 12 al 25 d'agost",
        "hasWater": true
      },
      {
        "id": "738",
        "name": "Jardins de Clotilde Cerdà",
        "address": "C. de la Marina, 197",
        "latitude": 41.40016398,
        "longitude": 2.17860998,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "739",
        "name": "Casal Cívic i Comunitari Berga",
        "address": "Pl. de Sant Joan, s/n",
        "latitude": 42.1022529,
        "longitude": 1.2352668,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "740",
        "name": "Casal cívic i comunitari de Rubí",
        "address": "C. Magallanes, 60, 08191 Rubí",
        "latitude": 41.49008458,
        "longitude": 2.03570031,
        "openHours": "dl. a dv. 09:00 - 21:00 || dg. 10:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "743",
        "name": "Casal Cívic i Comunitari Cardona",
        "address": "Av. de Pau Casals, s/n",
        "latitude": 41.9127851,
        "longitude": 1.6750597,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "744",
        "name": "Piscina municipal de Montjuïc",
        "address": "Av. Miramar, 31-37",
        "latitude": 41.36905617,
        "longitude": 2.16459632,
        "openHours": "dl. a dv. 11:00 - 19:00 | ds. 11:00 - 20:30 | dg. 11:00 - 20:30",
        "hasWater": false
      },
      {
        "id": "745",
        "name": "Espai de gent gran M. Aurèlia Capmany",
        "address": "Enric Granados, 47",
        "latitude": 41.39028642,
        "longitude": 2.15890969,
        "openHours": "Juliol i Setembre: dl. a dv. 09:15 - 13:15 i 16:30 - 19:30 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "746",
        "name": "Casal de gent gran Horta",
        "address": "Feliu i Codina, 37",
        "latitude": 41.43435253,
        "longitude": 2.16159308,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 13:30 i 16:00 - 20:00 | ds. 16:00 - 20:00 | dg. 16:00 - 20:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "747",
        "name": "Casal de barri Can Travi de la Vall d'Hebron",
        "address": "Av. Cardenal Vidal i Barraquer, 45",
        "latitude": 41.43287946,
        "longitude": 2.1514708,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 14:00 i 16:00 - 20:00 | ds. 10:00 - 14:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "749",
        "name": "Bosquet de Vil·la Flora",
        "address": "C. Via Cannetum, 4",
        "latitude": 41.59100204,
        "longitude": 2.57257022,
        "openHours": "dl. a dv. 9:00 - 14:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "750",
        "name": "Rambla del Ferrocarril, a la zona on hi ha la pèrgola",
        "address": "Pg. del Ferrocarril, 7",
        "latitude": 41.48496921,
        "longitude": 2.03468723,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "751",
        "name": "CEM Júpiter",
        "address": "C. Agricultura, 232",
        "latitude": 41.41764866,
        "longitude": 2.202128,
        "openHours": "dl. a dv. 07:00 - 23:00 | ds. 09:00 - 20:00 | dg. 09:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "754",
        "name": "Piscina descoberta municipal",
        "address": "Pg. Fluvial, s/n, 08150 Parets del Vallès",
        "latitude": 41.57085524,
        "longitude": 2.23526918,
        "openHours": "09:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "758",
        "name": "Oficines municipals de Serveis econòmics",
        "address": "Pl. Major, 5",
        "latitude": 41.72342072,
        "longitude": 1.82733535,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "759",
        "name": "CCC Virginia Amposta",
        "address": "C. d'Antoni Mampel, 1-3, 08620 Sant Vicenç dels Horts",
        "latitude": 41.39892636,
        "longitude": 2.00927922,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "760",
        "name": "Centre cívic Molí de Vent",
        "address": "C. aigua, 203-205",
        "latitude": 41.22084777,
        "longitude": 1.70988271,
        "openHours": "09:30 - 13:00 i 16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "762",
        "name": "Plaça l'Unitat",
        "address": "Pl. l'Unitat",
        "latitude": 41.51742354,
        "longitude": 2.13038223,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "763",
        "name": "Casal Cívic i Comunitari Badalona - Pomar",
        "address": "Av. de Sabadell, s/n",
        "latitude": 41.4652275,
        "longitude": 2.2478778,
        "openHours": "dl. a dv. 09:00 - 14:00 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "764",
        "name": "Plaça Antoni Escudé",
        "address": "Pl. Antoni Escudé",
        "latitude": 41.58363638,
        "longitude": 2.01745029,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "765",
        "name": "Biblioteca municipal",
        "address": "C. Mestre Joan Batlle, 6",
        "latitude": 41.65448593,
        "longitude": 2.22304278,
        "openHours": "dl. i dc. 16:00 - 20:30 | dt. i dj. 09:30 - 13:30 | dv. 09:30 - 13:30 | Tancat del 12 al 25 d'agost",
        "hasWater": true
      },
      {
        "id": "768",
        "name": "AVV La Central",
        "address": "Pl. dels Països Catalans, baixos – bloc 1",
        "latitude": 41.53996114,
        "longitude": 1.89791363,
        "openHours": "dl. a dg. 17:00 - 21:00 || Agost: dl. a dv. 17:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "770",
        "name": "La Cova- Espai jove",
        "address": "Pg. Immaculada Concepció 28",
        "latitude": 41.52880902,
        "longitude": 1.68376979,
        "openHours": "dll. a dv. 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "771",
        "name": "Parc de Can Julià",
        "address": "C. Bonaventura Calopa, s/n",
        "latitude": 41.34401232,
        "longitude": 2.04642567,
        "openHours": "09:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "773",
        "name": "Piscines del Centre Esportiu Municipal Cotxeres Borbó",
        "address": "C. Ramón Albó, 47-57",
        "latitude": 41.42647835,
        "longitude": 2.17706037,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:00 | dg. 09:00 - 14:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "774",
        "name": "Piscina municipal de La Maurina",
        "address": "C. Felip II, 39",
        "latitude": 41.56389808,
        "longitude": 1.9934219,
        "openHours": "10:10 - 14:30 i 15:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "775",
        "name": "Casal Cívic i Comunitari Terrassa - les Arenes",
        "address": "C. del Farell, 2",
        "latitude": 41.5728014,
        "longitude": 2.0316079,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "777",
        "name": "NOMDONALAGANA, SCCL",
        "address": "C. Pere IV, 433 (baixos A)",
        "latitude": 41.41449002,
        "longitude": 2.20638107,
        "openHours": "Juliol i Setembre: dt. a dv. 10:00 - 14:00 | ds. 10:00 - 14:00 || Agost: dl. a dv. 10:00 - 14:00 | a partir del 14 d'agost | ds. 10:00 - 14:00 | Tancat a partir del 15 d'agost",
        "hasWater": true
      },
      {
        "id": "778",
        "name": "Casal Cívic i Comunitari Badalona - Sant Crist",
        "address": "C. de Coll i Pujol, s/n",
        "latitude": 41.4539739,
        "longitude": 2.2177133,
        "openHours": "dl. a dv. 09:00 - 13:30 i 15:00 - 21:00 | ds. 10:00 - 14:00 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "779",
        "name": "Casal de cultura L'escola",
        "address": "Pl. de l'ajuntament, s/n",
        "latitude": 41.63767056,
        "longitude": 1.91139771,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "780",
        "name": "Centre cívic de Mar",
        "address": "Pg. Marítim, 73",
        "latitude": 41.21699074,
        "longitude": 1.73146661,
        "openHours": "09:30 - 13:00 i 16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "782",
        "name": "CEM La Plana - DUIN",
        "address": "Pl. Catalunya, s/n",
        "latitude": 41.37483769,
        "longitude": 2.08820529,
        "openHours": "dl. a dv. 07:00 - 22:30 (piscina fins 22:00) | ds. 08:00 - 20:00 | dg. i festius 09:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "783",
        "name": "Mercat de Sant Martí",
        "address": "C. Puigcerdà, 206-212",
        "latitude": 41.41862692,
        "longitude": 2.20529841,
        "openHours": "Juliol i Setembre: dl. a dj. 07:30 - 14:00 | dv. 16:00 - 20:00 | ds. 07:30 - 14:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "784",
        "name": "Piscina municipal d'Arenys de Munt",
        "address": "Ctra. Lourdes, 25, 08358 Arenys de Munt, Barcelona",
        "latitude": 41.61649241,
        "longitude": 2.52943732,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "786",
        "name": "CEM Sagrada Família",
        "address": "C. Cartagena, 231-239",
        "latitude": 41.40729134,
        "longitude": 2.17932025,
        "openHours": "Juliol: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 15:00 i 17:00 - 20:00 | dg. 09:00 - 15:30 || Agost: dl. a dv. 07:00 - 23:00 | ds. 09:00 - 15:00 || Setembre: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:00 | dg. 08:30 - 15:30",
        "hasWater": true
      },
      {
        "id": "787",
        "name": "Centre cívic Can Puiggener",
        "address": "C. d'Archidona, 3, 08208 Sabadell, Barcelona",
        "latitude": 41.56529696,
        "longitude": 2.10405628,
        "openHours": "09:00 - 14:30 i 15:30 - 21:00",
        "hasWater": false
      },
      {
        "id": "789",
        "name": "Biblioteca Francesc Candel",
        "address": "Amnistia Internacional, 10",
        "latitude": 41.36180916,
        "longitude": 2.13629497,
        "openHours": "Juliol i Setembre: dt. i dv. 09:30 - 13:30 i 15:00 - 20:00 | dl. i dc. 15:00 - 20:00 | dj. 09:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "791",
        "name": "Casal d'avis centre cívic i cultural El Rieral",
        "address": "C. Anna Mogas, 130, 08510 Bigues i Riells del Fai",
        "latitude": 41.68150904,
        "longitude": 2.20615009,
        "openHours": "16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "792",
        "name": "Casal de gent gran Sant Martí",
        "address": "C. Selva de Mar, 215",
        "latitude": 41.41660573,
        "longitude": 2.19858058,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:30 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "794",
        "name": "Piscina municipal Puigvert",
        "address": "C. País Valencià, 1",
        "latitude": 41.61385646,
        "longitude": 2.09166949,
        "openHours": "07:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "795",
        "name": "Jardins Països Catalans",
        "address": "C. Manila, 19",
        "latitude": 41.48208715,
        "longitude": 2.32814555,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "797",
        "name": "Centre cívic Arraona- Merinals",
        "address": "2, Pl. del Pla de l'Amor, 2, 08192 Sabadell, Barcelona",
        "latitude": 41.54241845,
        "longitude": 2.09082656,
        "openHours": "09:00 - 13:30",
        "hasWater": false
      },
      {
        "id": "798",
        "name": "Biblioteca Josep Roig i Raventós",
        "address": "Pl. Catalunya, s/n, 08870 Sitges, Barcelona",
        "latitude": 41.24169871,
        "longitude": 1.81095238,
        "openHours": "dl., dj. i dv. 15:30 - 20:00 | dt. i dc. 10:00 - 14:00 i 15:30 - 20:00 | ds. 10:00 - 14:00 i dg. tancat || Tancat per vacances del 12 al 29 d'agost",
        "hasWater": true
      },
      {
        "id": "801",
        "name": "Centre cívic de l'Escorxador",
        "address": "C. Escorxador, s/n",
        "latitude": 41.44165714,
        "longitude": 1.85805068,
        "openHours": "09:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "802",
        "name": "Parc del Pont Romà",
        "address": "Pl. del Pont Romà",
        "latitude": 41.42585284,
        "longitude": 1.79049457,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "803",
        "name": "Escoles velles",
        "address": "C. Nou, 80",
        "latitude": 41.45117511,
        "longitude": 1.70215844,
        "openHours": "dl. a ds. 10:00 - 13:00 i 17:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "804",
        "name": "Parc Ibèric (Can Fatjó)",
        "address": "Parc Ibèric (Can Fatjó)",
        "latitude": 41.49030528,
        "longitude": 2.0269476,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "809",
        "name": "Centre cívic El Sortidor",
        "address": "Pl. del Sortidor, 12",
        "latitude": 41.37209886,
        "longitude": 2.16254838,
        "openHours": "Juliol: dl. a dv. 08:30 - 21:00 | ds. 10:00 - 14:00 i 16:00 - 21:00 | dg. 10:00 - 14:00 || Agost: Tancat || Setembre: dl. a dv. 08:30 - 22:00 | ds. 10:00 - 14:00 i 16:00 - 21:00 | dg. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "810",
        "name": "Jardins de la Maternitat",
        "address": "Trav. de les Corts, 159",
        "latitude": 41.38347797,
        "longitude": 2.12491046,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 22:00 | ds. 07:00 - 21:00 | dg. 10:00 - 21:00 || Setembre: dl. a dv. 07:00 - 22:00 | ds. 07:00 - 20:00 | dg. 10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "813",
        "name": "Casal Cívic i Comunitari Granollers - Casal",
        "address": "C. Nou, 22",
        "latitude": 41.6071671,
        "longitude": 2.2839107,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 13:30 i 15:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "814",
        "name": "Torre Barrina",
        "address": "Ctra. de Collblanc, 67",
        "latitude": 41.37549204,
        "longitude": 2.11753501,
        "openHours": "09:00 - 20:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "815",
        "name": "Torre Folch",
        "address": "C. del Castell, 27",
        "latitude": 41.58537116,
        "longitude": 2.1808067,
        "openHours": "dl. a dv. 16:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "816",
        "name": "CEM Can Ricart",
        "address": "C. Sant Oleguer, 10",
        "latitude": 41.37752773,
        "longitude": 2.17076135,
        "openHours": "dl. a dv. 07:00 - 22:00 | ds. 09:00 - 20:00 | dg. 09:00 - 14:30",
        "hasWater": false
      },
      {
        "id": "818",
        "name": "Biblioteca de Canet de Mar - P. Gual i Pujadas",
        "address": "Ra. Sant Domènec, 1A",
        "latitude": 41.58820301,
        "longitude": 2.58173917,
        "openHours": "dl., dc. i dj. 15:00 - 20:00 | dt. 09:00 - 13:30 i 15:00 - 20:00 | dv. 09:00 - 13:30",
        "hasWater": true
      },
      {
        "id": "820",
        "name": "Piscines municipals",
        "address": "C. Mariapfarr, 8",
        "latitude": 41.60413023,
        "longitude": 2.02063561,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "821",
        "name": "Centre cívic Casinet d'Hostafrancs",
        "address": "C. Rector Triadó, 53",
        "latitude": 41.37785832,
        "longitude": 2.14322206,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 14:30 i 16:30 - 21:30 | ds. 09:00 - 14:30 i 16:00 - 21:30 | dg. Indefinit || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "822",
        "name": "Casal cívic Montserrat/Torre-sana/Vilardell",
        "address": "C. de Salamanca, 35",
        "latitude": 41.56058599,
        "longitude": 2.03865606,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00- 14:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "823",
        "name": "Complex esportiu DUIN Can Zam",
        "address": "C. Víctor Hugo, s/n, 08924 Santa Coloma de Gramenet, Barcelona",
        "latitude": 41.45559564,
        "longitude": 2.2026926,
        "openHours": "07:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "824",
        "name": "Interior Illa C. Ermita de Sant Sixt",
        "address": "C. Ermita de Sant Sixt",
        "latitude": 41.92966027,
        "longitude": 2.23902594,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "825",
        "name": "CEM Can Dragó",
        "address": "C. Rosselló i Pòrcel, 7",
        "latitude": 41.43654735,
        "longitude": 2.18308609,
        "openHours": "dl. a dv. 07:00 - 22:45 | ds. 09:00 - 20:45 | dg. 09:00 - 13:45",
        "hasWater": false
      },
      {
        "id": "826",
        "name": "Centre cívic Soledat Sans",
        "address": "C. Maria Montessori, 2",
        "latitude": 41.38826834,
        "longitude": 2.06167937,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "827",
        "name": "Biblioteca Ponent",
        "address": "Pl. Ovidi Montllor, 5, 08206 Sabadell, Barcelona",
        "latitude": 41.55626443,
        "longitude": 2.08931708,
        "openHours": "15:30 - 20:30",
        "hasWater": false
      },
      {
        "id": "828",
        "name": "Mas Bagà",
        "address": "Av. Mas Bagà, 24",
        "latitude": 41.64027455,
        "longitude": 2.40511934,
        "openHours": "08:00 - 14:30",
        "hasWater": true
      },
      {
        "id": "830",
        "name": "Oficina de turisme",
        "address": "C. Hermenegild Clascar, 2",
        "latitude": 41.34613262,
        "longitude": 1.69631005,
        "openHours": "dl. a ds. 9:30 - 13:30 i 15:00 - 18:00 | dg. i festius 10:00 - 13:00",
        "hasWater": true
      },
      {
        "id": "831",
        "name": "Casal de la gent gran Les Magnòlies",
        "address": "C. Progrés, 1",
        "latitude": 41.4127537,
        "longitude": 1.92831958,
        "openHours": "Juliol: 09:00 - 13:00 i 17:00 - 20:30 || Agost: 17:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "835",
        "name": "Grup ECOS",
        "address": "Casp, 43 (baixos)",
        "latitude": 41.39200805,
        "longitude": 2.17404951,
        "openHours": "Juliol i Setembre: dl. a dv. 08:00 - 20:00 || Agost: dl. a dv. 09:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "837",
        "name": "Casal de barri del Maresme",
        "address": "Puigcerdà, 100-102",
        "latitude": 41.413925,
        "longitude": 2.21152302,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 14:00 i 16:30  - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "840",
        "name": "Casal de Joves",
        "address": "C. Pere Tomic, 1 baixos",
        "latitude": 42.25255063,
        "longitude": 1.8597652,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "844",
        "name": "Casal Cívic i Comunitari Santa Perpètua de Mogoda",
        "address": "C. de Ramon d'Abadal, s/n",
        "latitude": 41.7876571,
        "longitude": 1.8898848,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. i dg. 16:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "845",
        "name": "CRAI Biblioteca de Física i Química (UB)",
        "address": "Av. Diagonal, 645",
        "latitude": 41.38491674,
        "longitude": 2.1163939,
        "openHours": "Juliol i Setembre: dl. a dv. 08:00 - 20:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "847",
        "name": "Oficina Atenció Ciutadà (OAC)",
        "address": "Pl. Igualtat, 1",
        "latitude": 41.47964465,
        "longitude": 2.31809242,
        "openHours": "dl., dt., dc. i dv. 08:30 - 14:00 | dj. 08:30 - 14:00 i 16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "848",
        "name": "Biblioteca Antoni Pladevall i Font",
        "address": "Ctra. de Balenyà, 101",
        "latitude": 41.87141523,
        "longitude": 2.28463039,
        "openHours": "dl. a dv. 15:30 - 20:00 | dc. i dv. 10:00 - 13:30",
        "hasWater": false
      },
      {
        "id": "850",
        "name": "Casal de gent gran Josep Tarradellas",
        "address": "Pl. Caramelles, 3",
        "latitude": 41.38193808,
        "longitude": 2.16714618,
        "openHours": "Agost i Setembre: dl. a dv. 10:00 - 12:30 i 15:00 - 19:30 | ds. 10:00 -12:30 i 15:00 - 19:30 | dg. 10:00 - 12:30 i 15:00 - 19:30 || Juliol: dl. a dv. 10:00 - 12:30 i 15:00 - 19:30 | ds. 10:00 - 12:30 i 15:00 - 19:30 | dg. 10:00 - 12:30 i 15:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "852",
        "name": "La Font del Ravató",
        "address": "c. Tagamanent, s/n",
        "latitude": 41.87996,
        "longitude": 2.29974,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "853",
        "name": "Ludoteca",
        "address": "Pg. Gallifa, 1 baixos",
        "latitude": 41.74425993,
        "longitude": 1.8073214,
        "openHours": "dt. i dj. 16:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "855",
        "name": "Biblioteca Ramon d'Alòs-Moner",
        "address": "Rbla. de Prim, 87-89",
        "latitude": 41.41634101,
        "longitude": 2.21149978,
        "openHours": "dt. 09:30 - 13:30 i 15:00 - 20:00 | dl., dc., dj. i dv. 15:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "856",
        "name": "Centre Cultural La  Casa Elizalde",
        "address": "València, 302",
        "latitude": 41.39451757,
        "longitude": 2.16588273,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 21:00 | ds. 09:00 - 14:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "857",
        "name": "Centre cívic Antoni Gaudí",
        "address": "Pl. de l'Estatut, 5",
        "latitude": 41.37322397,
        "longitude": 2.06946111,
        "openHours": "dl. a dv. 09:00 - 14:00 i 16:00 - 19:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "859",
        "name": "Casal Cívic i Comunitari Olesa de Montserrat",
        "address": "Ctra. de la Puda, s/n (Barri S. Bernat)",
        "latitude": 41.5495223,
        "longitude": 1.8656117,
        "openHours": "dl. a dv. 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "862",
        "name": "Jardins de Flora Tristan",
        "address": "C. de Padilla, 120",
        "latitude": 41.40427803,
        "longitude": 2.18006083,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "864",
        "name": "Teatre de Palafolls",
        "address": "C. Francesc Macià, 1",
        "latitude": 41.66852999,
        "longitude": 2.7484143,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "866",
        "name": "Centre cívic Palmira Domenech",
        "address": "C. de lo Gaiter, 112",
        "latitude": 41.33034048,
        "longitude": 2.10055042,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "867",
        "name": "Casa de cultura",
        "address": "C. Dr. Cuscó, 9",
        "latitude": 41.37714,
        "longitude": 1.72099281,
        "openHours": "11:00 - 18:00",
        "hasWater": false
      },
      {
        "id": "871",
        "name": "Sala polivalent de l'ajuntament",
        "address": "Pl. de l'Ajuntament, 1 (bx)",
        "latitude": 41.91653221,
        "longitude": 1.92523955,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "872",
        "name": "Jardins de Lina Ódena",
        "address": "C. Alí Bei, 115",
        "latitude": 41.39636177,
        "longitude": 2.18355611,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "873",
        "name": "Biblioteca Districte 6",
        "address": "Rbla. de Francesc Macià, 193",
        "latitude": 41.57732476,
        "longitude": 2.02586101,
        "openHours": "dl., dt. i dj. 16:00 - 20:00 | dc. i dv. 09:30 - 13:30 i 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "874",
        "name": "Complex de les piscines municipals d'estiu",
        "address": "C. Sant Jordi, s/n",
        "latitude": 41.75476113,
        "longitude": 2.12249464,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "875",
        "name": "Casal de les Escodines",
        "address": "C. Sant Bartomeu, 50 - 54",
        "latitude": 41.72247854,
        "longitude": 1.83048432,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "879",
        "name": "Piscina del Centre Esportiu Municipal Estació del Nord",
        "address": "C. Nàpols, 42-44",
        "latitude": 41.39393293,
        "longitude": 2.18318302,
        "openHours": "Juliol i Agost: dl. a dv. 06:30 - 22:45 | ds. 08:00 - 19:45 | dg. 09:00 - 14:45 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "880",
        "name": "Ajuntament de les Masies de Roda",
        "address": "Ctra. de Manlleu, s/n",
        "latitude": 41.98993635,
        "longitude": 2.30691595,
        "openHours": "09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "884",
        "name": "Cal Puigjaner",
        "address": "C. Creu Real, 18, 08640 Olesa de Montserrat, Barcelona",
        "latitude": 41.54682283,
        "longitude": 1.89430695,
        "openHours": "dc. a dv. 10:00 - 13:00 i 18:00 - 21:00 | ds. i dg. 11:00 - 13:00 i 18:00 - 21:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "886",
        "name": "Casal Font d'En Fargues",
        "address": "C. Pedrell, 67-69",
        "latitude": 41.42430609,
        "longitude": 2.16521958,
        "openHours": "Juliol: dl. 16:00 - 20:00 | dt. a dv. 09:00 - 14:00 i 16:00 - 20:00 || Agost: Tancat || Setembre: dl. a dv. 09:00 - 21:00  | ds. Indefinit",
        "hasWater": true
      },
      {
        "id": "887",
        "name": "Parc Central",
        "address": "Torrent, 101, 25, 08210 Barberà del Vallès, Barcelona",
        "latitude": 41.52085749,
        "longitude": 2.11202027,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "888",
        "name": "Poliesportiu municipal Marcel·lí Maneja",
        "address": "Ra. de l'Escorxador, 15",
        "latitude": 41.36150398,
        "longitude": 2.09629798,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "895",
        "name": "Casal de la gent gran",
        "address": "Av. Puig i Cadafalch, 2-4",
        "latitude": 41.55468909,
        "longitude": 2.40242911,
        "openHours": "dl. a dv. 10:00 - 13:00 || Tancat per actes Festa Major del 3 al 6 d'agost",
        "hasWater": false
      },
      {
        "id": "898",
        "name": "Piscines del Centre Esportiu Municipal Can Felipa",
        "address": "Pl. Josep Mª Huertas Claveria, 1",
        "latitude": 41.40365099,
        "longitude": 2.20048128,
        "openHours": "Juliol: dl. a dv. 06:00 - 23:00 | ds. 08:00 - 19:00 | dg. 09:00 - 15:00 || Agost: dl. a dv. 06:00 - 22:00 | ds. 08:00 - 19:00 | dg. 09:00 - 15:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "899",
        "name": "Centre cívic",
        "address": "Av. Catalunya, 135",
        "latitude": 41.37573255,
        "longitude": 1.71344819,
        "openHours": "11:00 - 18:00",
        "hasWater": false
      },
      {
        "id": "901",
        "name": "Jardins de Carme Biada",
        "address": "C. de Roger de Llúria, 132",
        "latitude": 41.39838236,
        "longitude": 2.16279951,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "902",
        "name": "Piscina municipal",
        "address": "C. de les Escoles, 3, 08775 Torrelavit, Barcelona",
        "latitude": 41.44873835,
        "longitude": 1.72956455,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "903",
        "name": "Plaça Frederica Montseny",
        "address": "C. Álaba, 3",
        "latitude": 41.56379152,
        "longitude": 2.04142043,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "905",
        "name": "Piscina municipal",
        "address": "C. Alfons XIII, 24",
        "latitude": 41.66221465,
        "longitude": 1.86366909,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "907",
        "name": "Piscines del Centre Esportiu Municipal Can Dragó",
        "address": "C. Roselló i Porcel, 7-11",
        "latitude": 41.43657491,
        "longitude": 2.18312662,
        "openHours": "dl. a dv. 10:30 - 19:00 | ds. 10:30 - 19:00 | dg. 10:30 - 19:00",
        "hasWater": false
      },
      {
        "id": "910",
        "name": "Centre de gent gran Cirerers",
        "address": "C. de Sant Francesc Sales, 1",
        "latitude": 41.36860472,
        "longitude": 2.0762918,
        "openHours": "Juny, juliol i setembre: dl. a dv. 09:00 - 20:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "911",
        "name": "Complex esportiu municipal Les Cremades",
        "address": "Zona esportiva, s/n",
        "latitude": 41.63681919,
        "longitude": 2.15940458,
        "openHours": "10:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "912",
        "name": "Bosc de Ca n'Oller",
        "address": "C. Sardenya, s/n, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.54709963,
        "longitude": 2.17487208,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "913",
        "name": "Ajuntament De Caldes De Montbui",
        "address": "Pl. de la Font del Lleó, 11",
        "latitude": 41.63452522,
        "longitude": 2.16222295,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "915",
        "name": "Casal Cívic i Comunitari Vilafranca del Penedès",
        "address": "C. de Peguera, 1",
        "latitude": 41.348478,
        "longitude": 1.1203958,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "916",
        "name": "Parc d’Occitània",
        "address": "Parc d’Occitània",
        "latitude": 41.93075427,
        "longitude": 2.24351161,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "917",
        "name": "Piscines del Centre Esportiu Municipal Maresme",
        "address": "C. Pallars, 484",
        "latitude": 41.41320651,
        "longitude": 2.21398209,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 23:00 | ds. 09:00 - 20:00 | dg. 09:00 - 15:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "919",
        "name": "Parc Joan Armengol",
        "address": "Camí d'Alt d'Alella",
        "latitude": 41.4864768,
        "longitude": 2.26995043,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "920",
        "name": "Casal de la gent gran",
        "address": "C. Sant Joan, 2",
        "latitude": 41.4749608,
        "longitude": 1.98103522,
        "openHours": "09:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "921",
        "name": "Casal Cívic i Comunitari Terrassa - Can roca",
        "address": "C. d'Alcoi, 81",
        "latitude": 41.5792874,
        "longitude": 1.9946351,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "922",
        "name": "Jardins del Carlit",
        "address": "C. Roger de Flor, 146",
        "latitude": 41.39730933,
        "longitude": 2.17527352,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "925",
        "name": "Escola Bressol Municipal Margalló",
        "address": "C. Concili de Trento, 249",
        "latitude": 41.42006016,
        "longitude": 2.203971,
        "openHours": "Juliol i Agost: Tancat | ds. 17:30 - 20:00 || Setembre: Tancat | Fins el 14: ds. 17:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "926",
        "name": "Casal de gent gran Baix Guinardó",
        "address": "Marina, 380",
        "latitude": 41.40944846,
        "longitude": 2.16813374,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:30 i 16:00 - 20:00 | ds. 16:30 - 20:30 | dg. 16:30 - 20:30 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "927",
        "name": "Biblioteca Maria Àngels Torrents I Rosés",
        "address": "C. Major, 42",
        "latitude": 41.45350783,
        "longitude": 1.70369771,
        "openHours": "dl. a dc. 15:00 - 20:00 | dj. 09:00 - 13:00 i 15:00 - 20:00 | dv. 09:00 - 13:00 || Del 28 de juliol al 18 d'agost tancat",
        "hasWater": false
      },
      {
        "id": "928",
        "name": "Casal Cívic i Comunitari el Prat de Llobregat - Lo Gaiter",
        "address": "C. de Lo Gaiter del Llobregat, 31",
        "latitude": 41.338048,
        "longitude": 2.0596114,
        "openHours": "dl., dc. i dv. 15:00 - 21:00 | dt. i dj. 10:00 - 13:00 - 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "929",
        "name": "Piscina Municipal de Can Rabassa",
        "address": "Camí de Vilassar, 18, 08410 Vilanova del Vallès",
        "latitude": 41.54297923,
        "longitude": 2.30324135,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "932",
        "name": "Penya arlequinada sports",
        "address": "C. Ca n'avellaneda, 4",
        "latitude": 41.59377989,
        "longitude": 2.06563694,
        "openHours": "09:00 - 14:00 i 16:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "935",
        "name": "Torre de les Monges",
        "address": "C. Vilaseca",
        "latitude": 42.0599377,
        "longitude": 2.25484962,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "936",
        "name": "Casal de barri Raval",
        "address": "C. Reina Amàlia, 31",
        "latitude": 41.37693979,
        "longitude": 2.16717884,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 21:00 | ds. 10:00 - 14:00 i 16:00 - 21:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "937",
        "name": "Casal Cívic i Comunitari Sant Adrià de Besòs - Casal",
        "address": "C. Major, 8-10",
        "latitude": 41.433612,
        "longitude": 2.2151098,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 14:00  i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "938",
        "name": "Piscina municipal La Blava",
        "address": "Av. del Mas Picó, s/n, 08620 Sant Vicenç dels Horts",
        "latitude": 41.38370088,
        "longitude": 1.99510454,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "939",
        "name": "Parc dels Vivers",
        "address": "C. Verge de Núria, s/n",
        "latitude": 41.48747522,
        "longitude": 2.32254692,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "940",
        "name": "La Masoveria de Vil·la Flora",
        "address": "Ra. Gavarra, s/n",
        "latitude": 41.59159928,
        "longitude": 2.57262419,
        "openHours": "dt. a ds. 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "945",
        "name": "Mercat 11 Setembre",
        "address": "C. Verge de l'Assumpció, 32",
        "latitude": 41.51810947,
        "longitude": 2.12519608,
        "openHours": "dl. a ds. 9:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "948",
        "name": "Fabra i Coats: Fàbrica de Creació",
        "address": "C. Sant Adrià, 20",
        "latitude": 41.43375981,
        "longitude": 2.19081433,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 20:00 | ds. 10:00 - 21:00 | dg. 11:00 - 21:00 || Agost: dl. a dv. 09:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "949",
        "name": "Piscina del Centre Esportiu Municipal  Colom",
        "address": "La Rambla, 18",
        "latitude": 41.37796226,
        "longitude": 2.17624643,
        "openHours": "Juliol i Agost: dl. a dv. 06:45 - 23:15 | ds. 09:00 - 20:00 | dg. 09:00 - 14:30 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "950",
        "name": "Mercat de Hostafrancs",
        "address": "C. Creu Coberta, 93",
        "latitude": 41.37513354,
        "longitude": 2.14383234,
        "openHours": "Juliol i Setembre: dl. a dj. 07:00 - 14:00 i 17:00 - 20:00 | dv. 07:00 - 20:00 | ds. 07:00 - 15:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "951",
        "name": "Cal Ninyo (zona de bar)",
        "address": "C. Major, 43",
        "latitude": 41.34664909,
        "longitude": 2.04163836,
        "openHours": "dl. a dj. 09:00 - 22:00 | dv. 09:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "952",
        "name": "Piscina Ca N'oriach",
        "address": "Rbla. Navacerrada",
        "latitude": 41.57050706,
        "longitude": 2.09283615,
        "openHours": "10:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "954",
        "name": "L'escorxador",
        "address": "C. Escorxador, 19",
        "latitude": 41.34938655,
        "longitude": 1.69683577,
        "openHours": "9:00 - 14:00 i 16:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "956",
        "name": "Recepció del Teatre Alegria",
        "address": "C. Gaudí, 15",
        "latitude": 41.5641599,
        "longitude": 2.01083025,
        "openHours": "06:00 - 16:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "959",
        "name": "Biblioteca Sofia Barat",
        "address": "C. Girona, 64-68",
        "latitude": 41.39470603,
        "longitude": 2.17152154,
        "openHours": "Juliol i Setembre: dc. i dv. 09:30 - 13:30 i 15:30 - 20:00 | dl. i dj. 15:30 - 20:00 | dt. 09:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "960",
        "name": "Casal de gent gran Quatre Cantons",
        "address": "C. Camí Antic de Valencia, 96",
        "latitude": 41.40679377,
        "longitude": 2.20401323,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:30 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "961",
        "name": "Museu Reial Monestir de Santa Maria de Pedralbes",
        "address": "Baixada del Monestir, 9",
        "latitude": 41.39534027,
        "longitude": 2.11211986,
        "openHours": "dt. a dv. 10:00 - 17:00 | ds. 10:00 - 19:00 | dg. 10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "963",
        "name": "Casal gent gran Sant Jordi",
        "address": "C. Galende, 1, 08150 Parets del Vallès",
        "latitude": 41.5635118,
        "longitude": 2.22796745,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "964",
        "name": "Biblioteca Ignasi Iglésias - Can Fabra",
        "address": "Segre, 24-32",
        "latitude": 41.43451276,
        "longitude": 2.19088799,
        "openHours": "dl., dc., dj. i dv. 09:30 - 20:30 | dt. 09:30 - 13:30 i 15:30 - 20:30 | Sala d'estudi: dl. a dj. 20:30 - 00:00 | ds. 10:00 - 14:00 i 16:00 - 20:00 | dg. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "966",
        "name": "Els Vienesos",
        "address": "C. Segarra, 12",
        "latitude": 41.48511548,
        "longitude": 2.30727542,
        "openHours": "dt., dc. i dj. 16:30 - 20:30 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "967",
        "name": "Biblioteca Guinardó - Mercè Rodoreda",
        "address": "Camèlies, 76-80",
        "latitude": 41.41434447,
        "longitude": 2.16533596,
        "openHours": "dl., dt., dc. i dv. 09:30 - 13:30 i 15:30 - 20:30 | dj. 09:30 - 20:30 | Sala d'estudi: dl. a dj. 20:30 - 00:00 | ds. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "969",
        "name": "Casal de la gent gran",
        "address": "Pg. de Can ferrer del Mas, 11",
        "latitude": 41.42980014,
        "longitude": 1.78535616,
        "openHours": "Juliol: dl. a dv. 10:00 - 12:45 i 15:00 - 19:45|| Agost: dl. a dv. 15:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "970",
        "name": "Biblitoteca Vapor Badia",
        "address": "C. de les Tres Creus, 127, 129, 08202 Sabadell, Barcelona",
        "latitude": 41.54673674,
        "longitude": 2.114503,
        "openHours": "15:30 - 21:30",
        "hasWater": false
      },
      {
        "id": "971",
        "name": "Bosquet de Can Sedó",
        "address": "C. Rocacorba, s/n",
        "latitude": 41.75020705,
        "longitude": 2.12016282,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "972",
        "name": "Jardins d'Emma de Barcelona",
        "address": "C. Comte Borrell, 159",
        "latitude": 41.38239259,
        "longitude": 2.15518075,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "973",
        "name": "Espai natural de Santiga",
        "address": "Nucli antic de Santiga - 08130 Santiga - Santa Perpètua de Mogoda",
        "latitude": 41.53451739,
        "longitude": 2.15224473,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "975",
        "name": "Passeig Pep Ventura",
        "address": "Pg. Pep Ventura",
        "latitude": 41.92488174,
        "longitude": 2.24676176,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "976",
        "name": "Casal de la gent gran Can Monteys",
        "address": "C. de França, 26",
        "latitude": 41.6718207,
        "longitude": 2.40120421,
        "openHours": "15:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "977",
        "name": "Centre Esportiu Municipal Turó de la Peira",
        "address": "C. Sant Iscle, 50",
        "latitude": 41.43286141,
        "longitude": 2.17218446,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 23:15 | ds. 09:00 - 21:15 | dg. 09:00 - 14:30 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "978",
        "name": "Parc del Pla de Fornells",
        "address": "C. Nou Barris, 14",
        "latitude": 41.44857162,
        "longitude": 2.1766825,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "980",
        "name": "Parc Roqueta",
        "address": "C. Sebastià Roqueta, s/n",
        "latitude": 41.85980209,
        "longitude": 2.22907217,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "981",
        "name": "Plaça Amistat",
        "address": "C. Reus, s/n",
        "latitude": 41.44036025,
        "longitude": 2.21929478,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "982",
        "name": "Parc de l'Aigua",
        "address": "Pl. Francesc Moragues Barr, 2, 08181 Sentmenat, Barcelona",
        "latitude": 41.61044019,
        "longitude": 2.13471264,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "983",
        "name": "Casal social",
        "address": "C. Països Catalans, s/n",
        "latitude": 41.78985606,
        "longitude": 1.99174475,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "987",
        "name": "Parc de la Muntanyeta",
        "address": "C. Mare de Déu del Pilar",
        "latitude": 41.34216592,
        "longitude": 2.03533368,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "988",
        "name": "CEM Maresme",
        "address": "C. del Pallars, 484",
        "latitude": 41.4122465,
        "longitude": 2.21342447,
        "openHours": "dl. a dv. 07:00 - 23:00 | ds. 09:00 - 20:00 | dg. 09:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "989",
        "name": "Espai de lectura",
        "address": "Pl. vella, 5",
        "latitude": 41.75148673,
        "longitude": 2.12039359,
        "openHours": "dl. a dv. 16:30 - 20:00. En episodis de calor intensa consultar a l'Ajuntament l'horari de matí.",
        "hasWater": true
      },
      {
        "id": "990",
        "name": "Centre cívic el Coll - La Bruguera",
        "address": "C. Aldea, 15",
        "latitude": 41.41860438,
        "longitude": 2.14988651,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 14:00 i 16:00 - 22:00 | ds. 10:00 - 14:00 i 17:00 - 21:00 | dg. 17:00 - 21:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "992",
        "name": "Sala de plens de l'ajuntament",
        "address": "Pl. de la Vila, 1",
        "latitude": 41.57467051,
        "longitude": 2.48337001,
        "openHours": "09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "994",
        "name": "Parc de Torreblanca",
        "address": "Ctra. Reial, 159",
        "latitude": 41.37848542,
        "longitude": 2.05639338,
        "openHours": "10:00 - 21:45 || Setembre 10:00 - 19:45",
        "hasWater": true
      },
      {
        "id": "996",
        "name": "Palau Firal",
        "address": "C. Castelladral, 5 -7",
        "latitude": 41.73880557,
        "longitude": 1.8471999,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "997",
        "name": "Piscines del Centre Esportiu Municipal Putxet",
        "address": "C. Marmellà, 23",
        "latitude": 41.40972338,
        "longitude": 2.14131003,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:00 | dg. 09:00 - 14:30 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "998",
        "name": "Vestíbul CCCB planta -1",
        "address": "C. de Montalegre, 5",
        "latitude": 41.38374067,
        "longitude": 2.1668637,
        "openHours": "Juliol: dl. a dv. 11:00 - 20:00 | ds. 11:00 - 20:00 | dg. 11:00 - 20:00 || Agost: dl. a dv. 11:00 - 20:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1002",
        "name": "Biblioteca de l'Escola d'Enginyeria Barcelona Est (UPC)",
        "address": "C. Eduard Maristany, 16",
        "latitude": 41.41351722,
        "longitude": 2.2207628,
        "openHours": "Juliol: dl. a dv. 08:30 - 14:00 || Agost: Tancat || Setembre: Del 1-8: dl. a dv. 08:30 - 14:00 | Després: dl. a dj. 08:30 - 20:30 | dv. 08:30 - 14:00",
        "hasWater": true
      },
      {
        "id": "1003",
        "name": "Parc del carrer Chueca (Can Vallhonrat)",
        "address": "Parc del C. Chueca (Can Vallhonrat)",
        "latitude": 41.47289579,
        "longitude": 2.03349115,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1005",
        "name": "Espai cívic Centre",
        "address": "C. Trinitat, 12",
        "latitude": 41.58003448,
        "longitude": 1.62207865,
        "openHours": "09:00 - 14:00 (en cas d'onada de calor obert fins 18:00)",
        "hasWater": true
      },
      {
        "id": "1007",
        "name": "Casal Cívic i Comunitari Terrassa - Ca n'aurell",
        "address": "C. de Nicolau Talló, 191",
        "latitude": 41.5620194,
        "longitude": 1.9864111,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1009",
        "name": "Museu municipal el Castell MMUC",
        "address": "C. Castell, 35, 08191 Rubí",
        "latitude": 41.49484427,
        "longitude": 2.02647308,
        "openHours": "dc. 16:00 - 20:00 | dj. a ds. 11:00 - 14:00 i 16:00 - 20:00 | dg. i festius 11:00 - 14:00 || Tancat a l'agost i l'1 de setembre",
        "hasWater": false
      },
      {
        "id": "1010",
        "name": "Parc de Sant Martí",
        "address": "C. Menorca, 64",
        "latitude": 41.41985955,
        "longitude": 2.19811844,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1012",
        "name": "Parc de la Cogullada",
        "address": "C. ďEdison, 123",
        "latitude": 41.55155737,
        "longitude": 2.0035672,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1015",
        "name": "Casal Cívic i Comunitari Sabadell - Rogelio Soto",
        "address": "C. de Campoamor, 93-95",
        "latitude": 41.6564146,
        "longitude": 0.7986808,
        "openHours": "dl. a dv. 09:00 - 14:00 i 15:00 - 21:00 | ds. 10:00 - 13:30 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1016",
        "name": "Plaça Primer de Maig",
        "address": "Pl. Primer de Maig",
        "latitude": 41.57706498,
        "longitude": 2.0221358,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1017",
        "name": "Oficina d'atenció del Cros",
        "address": "Local 17, barri Sant Miquel del Cros",
        "latitude": 41.53304,
        "longitude": 2.41944,
        "openHours": "dl. a dv. 08:30 - 14:30",
        "hasWater": false
      },
      {
        "id": "1018",
        "name": "Centre cultural Remolar - Espai gent gran",
        "address": "C. de Ramon Llull, 12-16",
        "latitude": 41.32360207,
        "longitude": 2.09001998,
        "openHours": "dl. a dv. 10:00 - 13:00 i 16:00 - 20:00 | ds. i dg. 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1020",
        "name": "Ajuntament de Les Masies de Voltregà",
        "address": "Ctra. c-17z pk 70.4, 08508 Les Masies de Voltregà",
        "latitude": 42.01252738,
        "longitude": 2.25011556,
        "openHours": "dl. a dv. 08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1021",
        "name": "Parc de la Molinada",
        "address": "Av. Prat de la Riba, 11",
        "latitude": 41.4219254,
        "longitude": 1.99775053,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1022",
        "name": "Plaça Constitució",
        "address": "Pl. Constitució",
        "latitude": 41.52058486,
        "longitude": 2.12153525,
        "openHours": "Infeninti",
        "hasWater": true
      },
      {
        "id": "1025",
        "name": "Casal de gent gran Casc Antic",
        "address": "C. del Rec, 23-25",
        "latitude": 41.38601169,
        "longitude": 2.18231006,
        "openHours": "dl. a dv. 10:00 - 12:30 i 15:00 - 19:30",
        "hasWater": false
      },
      {
        "id": "1027",
        "name": "Espai veïnal Masnou Alt",
        "address": "Pl. Ramon i Cajal",
        "latitude": 41.48643302,
        "longitude": 2.31123514,
        "openHours": "dl. a dv. 15:00 - 17:00 || Agost Tancat",
        "hasWater": true
      },
      {
        "id": "1028",
        "name": "La Cruïlla Centre cívic del Pinar",
        "address": "Urbanització El Pinar, 1, 08191 Rubí",
        "latitude": 41.50876468,
        "longitude": 2.04578946,
        "openHours": "dl. a dv. 08:00 - 21:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1031",
        "name": "Parc de la Quintana",
        "address": "Av. Moianès, s/n",
        "latitude": 41.764659,
        "longitude": 2.147096,
        "openHours": "00:00 - 12:00",
        "hasWater": true
      },
      {
        "id": "1035",
        "name": "Bosc del Pujoló",
        "address": "Av. Mn. Cinto Verdaguer, s/n",
        "latitude": 41.8729083,
        "longitude": 2.28240046,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1038",
        "name": "Camet de la Colònia Güell",
        "address": "C. Barrau, s/n",
        "latitude": 41.3619738,
        "longitude": 2.02872193,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1039",
        "name": "Escola Bogatell",
        "address": "C. Ramon Turró, 74-76",
        "latitude": 41.3935702,
        "longitude": 2.1947428,
        "openHours": "Agost i Setembre: Tancat || Juliol: dl. a dv. 17:30 - 20:30 | ds. 17:30 - 20:30 | dg. 17:30 - 20:30",
        "hasWater": true
      },
      {
        "id": "1043",
        "name": "Parc dels Geranis (Av. Can Sucarrats)",
        "address": "Parc dels Geranis (Av. Can Sucarrats)",
        "latitude": 41.48647944,
        "longitude": 2.02047114,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1044",
        "name": "Biblioteca municipal",
        "address": "C. de Salvador Casas i Baltasar, 26, 08640 Olesa de Montserrat, Barcelona",
        "latitude": 41.54443817,
        "longitude": 1.89230514,
        "openHours": "dl., dt. i dc. 15:00 - 20:00 | dj. 09:30 - 13:00 i 15:00 - 20:00 | dv. 09:30 - 14:00",
        "hasWater": true
      },
      {
        "id": "1045",
        "name": "Piscina del Centre Esportiu Municipal Nova Icària",
        "address": "Av. Icària, 167",
        "latitude": 41.39235911,
        "longitude": 2.19799718,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 22:00 | dg. 08:00 - 15:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1047",
        "name": "Mercat de Carmel",
        "address": "C. Llobregós, 149",
        "latitude": 41.42388411,
        "longitude": 2.15556598,
        "openHours": "Juliol i Setembre: dl., dt. i dc. 07:30 - 14:00 | dj. 07:30 - 14:00 i 17:00 - 20:00 | dv. 07:00 - 20:30 | ds. 07:00 - 15:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1049",
        "name": "Centre cívic Parc Sandaru",
        "address": "C. Buenaventura Muñoz, 21",
        "latitude": 41.39171721,
        "longitude": 2.18473781,
        "openHours": "Juliol: dl. a dv. 09:00 - 14:00 i 16:00 - 20:00 | ds. 10:00 - 14:00 || Agost: Tancat || Setembre: dl. a dv. 08:00 - 14:00 i 16:00 - 20:00 | ds. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1051",
        "name": "Parc Turó del Drac",
        "address": "Pl. Busquets, s/n",
        "latitude": 41.59343975,
        "longitude": 2.57213183,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1052",
        "name": "Jaume Perich i Escala",
        "address": "Riera Sant Pere, 88",
        "latitude": 41.50476366,
        "longitude": 2.34711179,
        "openHours": "dl. a dj. 15:00 - 20:00 | dv. 09:00 - 14:00 | ds. i dg. tancat || Vacances del 5 al 25 agost",
        "hasWater": true
      },
      {
        "id": "1053",
        "name": "Centre cívic Gràcia",
        "address": "Pl. del Treball, 1",
        "latitude": 41.53749453,
        "longitude": 2.10271543,
        "openHours": "15:30 - 21:00",
        "hasWater": false
      },
      {
        "id": "1055",
        "name": "Casal Cívic i Comunitari Igualada - Montserrat",
        "address": "C. de les Orquídies, 7",
        "latitude": 41.5805831,
        "longitude": 1.6298735,
        "openHours": "Juliol: dl. a dv. 09:00 - 14:00 i 15:00 - 22:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1056",
        "name": "Museu de l’Esquerda",
        "address": "AV. Pere Baurier, 30",
        "latitude": 41.97716186,
        "longitude": 2.31271098,
        "openHours": "Juny i juliol: dt. a dv. 10:00 - 14:00 | dt. 17:00 - 19:00 || Agost:13 al 16 d’agost 10:00 - 14:00 | 20 al 31 d’agost 10:30 - 18:00 | Caps de setmana i festius 10:30 - 13:30 | dl. tancat || Tancat del 5 a l’11 d’agost",
        "hasWater": true
      },
      {
        "id": "1057",
        "name": "Biblioteca Clarà",
        "address": "C. Doctor Carulla, 22-24",
        "latitude": 41.39994059,
        "longitude": 2.12947391,
        "openHours": "Juliol i Setembre: dc i dj. 09:30 - 13:30 i 15:00 - 20:00 | dl., dt. i dv. 15:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1058",
        "name": "Biblioteca",
        "address": "C. Eduarrd Toldrà, s/n",
        "latitude": 41.53214086,
        "longitude": 2.07656293,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1060",
        "name": "Parc de la Barceloneta",
        "address": "Pg. Marítim de la Barceloneta, 15-21",
        "latitude": 41.38276437,
        "longitude": 2.19259131,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1064",
        "name": "Plaça Pere Calders",
        "address": "Pl. Pere Calders",
        "latitude": 41.32583011,
        "longitude": 2.10415547,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1065",
        "name": "Parc de Cal Sant Just",
        "address": "Rda. de la font, 28",
        "latitude": 41.46587216,
        "longitude": 1.81948605,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1066",
        "name": "Biblioteca Contravent",
        "address": "Pl. Països Catalans, 4",
        "latitude": 41.55174735,
        "longitude": 2.28629735,
        "openHours": "dl. i dt. 15:00 - 20:00 | dc. 10:00 - 14:00 i 15:00 - 20:00 | dj. 15:00 - 20:00 | dv. 09:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1067",
        "name": "Casal cívic Rogelio Soto",
        "address": "C. de Campoamor, 93-95, 08204 Sabadell, Barcelona",
        "latitude": 41.52637528,
        "longitude": 2.11050074,
        "openHours": "10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1069",
        "name": "Casal Can Massallera",
        "address": "C. Mallorca, 30",
        "latitude": 41.34175821,
        "longitude": 2.04270493,
        "openHours": "dl. a dv. 09:00 - 22:00 | ds. i dg. 10:00 - 14:00 i 17:00 - 21:00 | Agost: dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1075",
        "name": "Centre cívic Can Rull",
        "address": "C. de Sant Isidor, 51, 08206 Sabadell, Barcelona",
        "latitude": 41.55390728,
        "longitude": 2.08482378,
        "openHours": "09:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1076",
        "name": "Piscina municipal de Collsuspina",
        "address": "C. de l'esport",
        "latitude": 41.82685382,
        "longitude": 2.17676259,
        "openHours": "11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1077",
        "name": "Centre cívic Can Deu",
        "address": "Pl. de la Concòrdia, 13",
        "latitude": 41.38676631,
        "longitude": 2.1325047,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 22:00 | ds. 09:00 - 22:00 | dg. 10:00 - 14:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1078",
        "name": "Alberg de Joventut",
        "address": "Pl. Mil centenari, s/n",
        "latitude": 41.7246376,
        "longitude": 1.8261963,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1081",
        "name": "Centre cívic de Can Sunyer i Valldaina",
        "address": "C. Sant Llorenç de Morunys, 6 bis",
        "latitude": 41.456128,
        "longitude": 1.949213,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1082",
        "name": "Bilbioteca Josep Maria López Picó",
        "address": "Ptge. Bon Retir, 6, 08759 Vallirana, Barcelona",
        "latitude": 41.3899774,
        "longitude": 1.93461898,
        "openHours": "dl. i dj. 15:00 - 20:00 | dj. i dv. 09:30 a 13:30",
        "hasWater": true
      },
      {
        "id": "1083",
        "name": "Parc dels Països Catalans",
        "address": "C. de Pablo Ruiz Picasso, 18, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.53062886,
        "longitude": 2.18560382,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1085",
        "name": "Parc del Mamut Venux",
        "address": "Ctra. de Sant Boi, 59, 08620 Sant Vicenç dels Horts, Barcelona",
        "latitude": 41.39816665,
        "longitude": 2.00938034,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1086",
        "name": "Cal Frares",
        "address": "Pl. de l'Esglèsia, 1",
        "latitude": 41.56087244,
        "longitude": 1.52463544,
        "openHours": "09:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1089",
        "name": "Museu de Cultures del Món",
        "address": "Montcada, 12-14",
        "latitude": 41.38504154,
        "longitude": 2.18091092,
        "openHours": "dt. a ds. 11:00 - 19:00 | dg. 10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1090",
        "name": "Casal municipal de la Gent Gran",
        "address": "Av. de la Generalitat, s/n",
        "latitude": 41.6894162,
        "longitude": 2.16485796,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1091",
        "name": "Biblioteca Marc de Vilalba",
        "address": "C. Dr. Klein, 101",
        "latitude": 41.63951798,
        "longitude": 2.36093097,
        "openHours": "dt. i dj. 10:00 - 14:00 i 15:30 - 20:00 | dl. a dv. 15:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "1092",
        "name": "Casal de gent gran Poble-sec",
        "address": "Pl. del Sortidor, 12",
        "latitude": 41.37207713,
        "longitude": 2.16253311,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 13:00 i 16:00 - 19:30 | ds. 16:30 - 19:30 || Agost: dl. a dv. 16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1094",
        "name": "Biblioteca municipal Antoni Tort",
        "address": "C. Sala Boadella, 6",
        "latitude": 41.61542334,
        "longitude": 2.08789077,
        "openHours": "09:30 - 13:30 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1095",
        "name": "Piscina Can Salvi",
        "address": "Av. Constitució",
        "latitude": 41.44869772,
        "longitude": 1.96290906,
        "openHours": "17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1096",
        "name": "Parc de la Trinitat",
        "address": "Pg. Santa Coloma, 60",
        "latitude": 41.44925192,
        "longitude": 2.19528515,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": false
      },
      {
        "id": "1097",
        "name": "Parc Nou",
        "address": "Rda. Sud",
        "latitude": 41.3140112,
        "longitude": 2.0897174,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1098",
        "name": "Centre cívic Salvador Espriu",
        "address": "C. Tudona, s/n",
        "latitude": 41.38190997,
        "longitude": 2.07034794,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1099",
        "name": "Casal Cívic i Comunitari Cornellà de Llobregat - Riera",
        "address": "C. de Sant Jeroni, 47",
        "latitude": 41.3502008,
        "longitude": 2.0720441,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1100",
        "name": "Parc Pla del Maset",
        "address": "Parc Pla del Maset",
        "latitude": 41.91318967,
        "longitude": 2.23032939,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1102",
        "name": "Jardins de Ramon Margalef",
        "address": "Av. Estadi, 42-48",
        "latitude": 41.36591046,
        "longitude": 2.15317375,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": false
      },
      {
        "id": "1106",
        "name": "Centre cívic Sagrera - La Barraca",
        "address": "Martí Molins, 29",
        "latitude": 41.42397426,
        "longitude": 2.18915086,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 14:30 i 16:00 - 21:30 | ds. 10:00 - 14:00 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1107",
        "name": "Piscina municipal de La Clota",
        "address": "Pl. Clota, 1",
        "latitude": 41.42609187,
        "longitude": 2.14944607,
        "openHours": "Juliol i Agost: dl. a dv. 11:00 - 19:00 | ds. 11:30 - 19:30 | dg. 11:30 - 19:30 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1110",
        "name": "Biblioteca Can Butjosa",
        "address": "C. de la Salut, 50, 08150 Parets del Vallès",
        "latitude": 41.56102883,
        "longitude": 2.21932712,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1111",
        "name": "Sala Nou Casino",
        "address": "Pl. Anna Bosch, s/n",
        "latitude": 41.720814,
        "longitude": 2.272708,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1113",
        "name": "Biblioteca Vilapicina i la Torre Llobeta",
        "address": "Pl. Carmen Laforet, 11",
        "latitude": 41.42691626,
        "longitude": 2.17647017,
        "openHours": "Juliol i Setembre: dt., dc. i dv. 09:30 - 13:30 i 15:30 - 20:00 | dl. i dj. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1115",
        "name": "Casal cívic i comunitari Font dels Capellans",
        "address": "C. Granollers, s/n",
        "latitude": 41.72987301,
        "longitude": 1.83882462,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1117",
        "name": "Centre cívic Font de la Guatlla",
        "address": "Rabí Rubèn, 22",
        "latitude": 41.37045717,
        "longitude": 2.14760104,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 14:00 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1119",
        "name": "CEM Parc de la Ciutadella",
        "address": "Pg. Circumval·lació, 1",
        "latitude": 41.38535116,
        "longitude": 2.18633979,
        "openHours": "dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:00 | dg. 08:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1120",
        "name": "Centre cívic el Tacó",
        "address": "Av. Vilafranca del Penedès, 26",
        "latitude": 41.23445786,
        "longitude": 1.72686611,
        "openHours": "09:30 - 13:00 i 16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1121",
        "name": "Piscines del Centre Esportiu Municipal Guinardó",
        "address": "C. Telègraf, 31-45",
        "latitude": 41.4170195,
        "longitude": 2.17361919,
        "openHours": "dl. a dv. 11:00 - 19:00 | ds. 11:00 - 19:00 | dg. 11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1122",
        "name": "Local Rectoria de Valls de Torroella",
        "address": "Església del Sagrat Cor de la Colònia, Valls",
        "latitude": 41.847477,
        "longitude": 1.719547,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1124",
        "name": "Biblioteca Districte 5",
        "address": "C. Jocs Olímpics, 7",
        "latitude": 41.57563852,
        "longitude": 2.00965867,
        "openHours": "dl., dc. i dv. 16:00 - 20:00 | dt. i dj. 09:30 - 13:30 i 16:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1126",
        "name": "Parc Vall de Sau",
        "address": "Parc Vall de Sau",
        "latitude": 41.92902019,
        "longitude": 2.26486973,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1127",
        "name": "Centre cívic Teixonera",
        "address": "Arenys, 75",
        "latitude": 41.42252401,
        "longitude": 2.14459179,
        "openHours": "Juliol i Setembre: dl., dc., dj. i dv. 09:00 - 21:00 | dt. 09:00 - 14:00 i 16:00 - 21:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1128",
        "name": "Centre social El Mil·lenari",
        "address": "C. Àngel Guimerà, 1",
        "latitude": 41.38368908,
        "longitude": 2.07930106,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1129",
        "name": "Poliesportiu municipal Francesc Calvet",
        "address": "Av. de Barcelona, 45",
        "latitude": 41.36855087,
        "longitude": 2.06420979,
        "openHours": "Juny, juliol i setembre: dl. a dv. 06:30 - 22:30 | ds. 08:00 - 21:00 | dg. 09:00 - 14:30 || Agost fins 15/08: dl. a dv. 06:30 - 22:30 | ds. 08:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "1130",
        "name": "Piscina de les Fonts",
        "address": "Pg. Ferrocarril, 28",
        "latitude": 41.52528981,
        "longitude": 2.03465942,
        "openHours": "09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1133",
        "name": "Clinica Sant Antoni",
        "address": "C. Sant Eloi, 6-8",
        "latitude": 41.35574072,
        "longitude": 2.14351875,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1136",
        "name": "Casal Cívic i Comunitari Barcelona - Sant andreu",
        "address": "Gran de Sant Andreu, 22",
        "latitude": 41.4771666,
        "longitude": 2.1094809,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1137",
        "name": "Casal Cívic i Comunitari Torelló",
        "address": "C. de Rocaprevera, 31",
        "latitude": 42.0447017,
        "longitude": 2.2592711,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | ds. 10:00 - 13:30 i 15:30 - 21:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1139",
        "name": "AVV Poble Sec",
        "address": "C. Germans Casals, 14",
        "latitude": 41.54354531,
        "longitude": 1.89954736,
        "openHours": "dl. a dv. 18:00 - 20:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "1140",
        "name": "Can Lleonart",
        "address": "Pl. dels Germans Lleonart, 1",
        "latitude": 41.49275859,
        "longitude": 2.29480553,
        "openHours": "dl. a dv. 09:00 - 14:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "1141",
        "name": "Llar d'avis Dr. Llaverias",
        "address": "C. Lleida, 1",
        "latitude": 41.97568568,
        "longitude": 1.87827878,
        "openHours": "10:00 - 13:00 i 15:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "1144",
        "name": "Centre cívic Pere Pruna",
        "address": "C. Ganduixer, 130",
        "latitude": 41.40329664,
        "longitude": 2.13120796,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 14:00 i 16:00 - 21:00 | ds. 09:30 - 14:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1146",
        "name": "Biblioteca Maria Aurèlia Capmany",
        "address": "C. Eduard Toldrà, s/n",
        "latitude": 41.3576699,
        "longitude": 2.03301687,
        "openHours": "Juny: dl., dt., dc. i dv.: 15:00 - 20:00 | dj: 09:30 - 13:30 i 15:00 - 20:00 || Juliol: dl. a dt. 15:00 - 20:00 | dj 09:30 - 13:30 i 15:00 - 20:00 | dv: 09:30 - 15:00",
        "hasWater": true
      },
      {
        "id": "1147",
        "name": "Casal avis Sant Vicenç",
        "address": "Pl. Cal Ferrer",
        "latitude": 42.06224855,
        "longitude": 2.27339441,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1151",
        "name": "Biblioteca Xavier Benguerel",
        "address": "Av. del Bogatell, 17",
        "latitude": 41.39243899,
        "longitude": 2.19772799,
        "openHours": "Juliol i Setembre: dj. i dv. 09:30 - 13:30 i 15:30 - 20:00 | dt. 09:30 - 20:00 | dl. i dc. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1153",
        "name": "Museu municipal de Nàutica",
        "address": "C. Pujades Truch, 1",
        "latitude": 41.48277263,
        "longitude": 2.31574595,
        "openHours": "dj. i dv. 17:00 - 20:00 | ds. 11:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1155",
        "name": "Casal Cívic i Comunitari Badia del Vallès",
        "address": "Pl. de les Entitats, s/n",
        "latitude": 41.5103084,
        "longitude": 2.1107702,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1156",
        "name": "Piscina municipal de Martorelles",
        "address": "C. del Parc, s/n",
        "latitude": 41.52584789,
        "longitude": 2.23594325,
        "openHours": "10:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "1157",
        "name": "Casal Cívic i Comunitari Manresa - Mion Puigberenguer",
        "address": "Pl. de la Democràcia, 1",
        "latitude": 41.738344,
        "longitude": 1.8041056,
        "openHours": "dl. a dv. 09:00 - 13:30 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1159",
        "name": "Biblioteca de Gironella",
        "address": "Av. Països Catalans, s/n",
        "latitude": 42.03168253,
        "longitude": 1.88350719,
        "openHours": "15:00 - 20:00 | dt. 9:30 - 13:00",
        "hasWater": false
      },
      {
        "id": "1161",
        "name": "Parròquia de la Puríssima Concepció",
        "address": "C. Aragó, 299 (entrada C. Roger de Llúria, 70)",
        "latitude": 41.39451422,
        "longitude": 2.16716149,
        "openHours": "dl. a dv. 07:30 - 13:00 i 17:30 - 20:30 | ds. 07:30 - 13:00 i 17:30 - 20:30 | dg. 07:30 - 13:00 i 17:30 - 20:30",
        "hasWater": false
      },
      {
        "id": "1162",
        "name": "CRAI Biblioteca de Farmàcia i Ciències de l’Alimentació, seu Diagonal (UB)",
        "address": "Av. Joan XXIII, 27-31",
        "latitude": 41.38495575,
        "longitude": 2.12127416,
        "openHours": "Juliol i Setembre: dl. a dv. 08:30 - 20:30 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1163",
        "name": "Casal Cívic i Comunitari Sabadell - Creu de barberà",
        "address": "C. de la Verge de la Paloma, 19-21 (cant. C. Salvat Papasseït, 65)",
        "latitude": 41.5260842,
        "longitude": 2.113916,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1165",
        "name": "Pavelló municipal Vallirana",
        "address": "C. de l'Església, 30, 08759 Vallirana, Barcelona",
        "latitude": 41.38172152,
        "longitude": 1.92930527,
        "openHours": "Juny: 16:00 - 00:00 || Juliol: 08:00 - 13:30 i 16:00 - 21:00 || Última setmana agost: 17:00 - 00:00 || Setembre: 16:00 - 00:00",
        "hasWater": true
      },
      {
        "id": "1167",
        "name": "Biblioteca Poble-Sec Francesc Boix",
        "address": "Blai, 34",
        "latitude": 41.37395357,
        "longitude": 2.16404326,
        "openHours": "Juliol i Setembre: dt. i dj. 09:30 - 13:30 i 15:00 - 20:00 | dl. i dv. 15:00 - 20:00 | dc. 09:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1168",
        "name": "Piscina municipal",
        "address": "C. de la serradora, 2",
        "latitude": 41.71045368,
        "longitude": 2.53049772,
        "openHours": "10:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "1169",
        "name": "Passeig del riu",
        "address": "C. del riu, s/n",
        "latitude": 41.78416013,
        "longitude": 1.78156587,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1170",
        "name": "Biblioteca municipal Josep Badia i Moret",
        "address": "C. Torregassa, 35-37",
        "latitude": 41.66948397,
        "longitude": 2.26258755,
        "openHours": "dl., dt., dc. i dj. 15:30 - 20:00 | dv. 09:30 - 13:30 i 15:20 - 20:00 | ds. 09:30 - 13:30 | dg. tancat",
        "hasWater": false
      },
      {
        "id": "1171",
        "name": "Piscina municipal",
        "address": "Zona esportiva, s/n",
        "latitude": 41.5841057,
        "longitude": 1.77678205,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1174",
        "name": "Casal de la gent gran",
        "address": "C. Major, 10",
        "latitude": 41.44022426,
        "longitude": 1.86434101,
        "openHours": "09:00 - 13:00 i 15:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1175",
        "name": "Plaça Manuel Raventós",
        "address": "Pl. Manuel Raventós",
        "latitude": 41.42273087,
        "longitude": 1.7908547,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1178",
        "name": "Granja Soldevila",
        "address": "Camí de la Granja, s/n, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.52673937,
        "longitude": 2.18564803,
        "openHours": "dl. a dv. 9:00 - 15:00 || Tancat del 7 al 20 d'agost",
        "hasWater": true
      },
      {
        "id": "1179",
        "name": "Cases d'en Puig",
        "address": "Pl. de l'Agricultura, 2",
        "latitude": 41.3246326,
        "longitude": 2.09302309,
        "openHours": "Juliol: dl. a dv. 08:00 - 21:00 || Agost: dl. a dv. 08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1180",
        "name": "Can Granada - Taradell Jove",
        "address": "C. Ramon Pou, 60",
        "latitude": 41.87277573,
        "longitude": 2.28596721,
        "openHours": "dt. i dc. 09:00 - 13:00 | dl., dt., dc. i dj. 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1181",
        "name": "Biblioteca Barceloneta-La Fraternitat",
        "address": "Felícia Fuster i Viladecans, 8-10",
        "latitude": 41.37923223,
        "longitude": 2.188872,
        "openHours": "Juliol: dt. 09:30 - 13:30 i 15:00 - 20:00 | dl., dc. i dv. 15:00 - 20:00 | dj. 09:30 - 20:00 || Agost: Tancat || Setembre: dt. 09:30 - 13:30 | dl., dt., dc., dv. 15:00 - 20:00 | dj. 09:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "1182",
        "name": "Piscina municipal de Sant Llorenç",
        "address": "C. Castellsapera, 7",
        "latitude": 41.57719484,
        "longitude": 2.03061081,
        "openHours": "10:10 - 14:30 i 15:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1183",
        "name": "Oficina d'Atenció al Ciutadà",
        "address": "Pl. Major, 1",
        "latitude": 41.72317487,
        "longitude": 1.82697783,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1186",
        "name": "Mercat municipal",
        "address": "Av. de Santiga, s/n, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.53604291,
        "longitude": 2.18266042,
        "openHours": "Juliol: dl. a dj. 07:30 - 14:00 | dv. 07:30 - 20:00 | ds. 07:30 - 14:00 || Agost: dl. a dj. 07:30 - 14:00 | dv. 07:30 - 20:00 | ds. 07:30 - 14:00",
        "hasWater": true
      },
      {
        "id": "1187",
        "name": "Centre cívic Espai Gatassa",
        "address": "C. de Josep Montserrat i Cuadrada, 1",
        "latitude": 41.53785968,
        "longitude": 2.42847476,
        "openHours": "10:00 - 13:00 i 16:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1189",
        "name": "Jardins de Maria Matilde Almendros",
        "address": "Calàbria, 90-92",
        "latitude": 41.37930112,
        "longitude": 2.15627049,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "1192",
        "name": "Centre cívic Casa Orlandai",
        "address": "C. Jaume Piquet",
        "latitude": 41.39836028,
        "longitude": 2.12467171,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 14:00 i 16:00 - 20:00 | ds. 10:00 - 14:00 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1193",
        "name": "CEM Sardenya",
        "address": "C. Sardenya, 549",
        "latitude": 41.41214002,
        "longitude": 2.16218243,
        "openHours": "dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:00 | dg. 09:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1194",
        "name": "Centre cívic Cotxeres Borrell",
        "address": "Viladomat, 2-8",
        "latitude": 41.37556675,
        "longitude": 2.16291885,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 22:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1195",
        "name": "Ajuntament  (Casa consistorial)",
        "address": "Pl. Fèlix Figueras i Aragay, s/n",
        "latitude": 41.54414966,
        "longitude": 1.89135802,
        "openHours": "Juny i juliol: dl. a dv. 08:00 - 20:00 || Agost: dl. a dv. 08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1197",
        "name": "Complex esportiu Torribera",
        "address": "C. Castella, s/n, 08924 Santa Coloma de Gramenet, Barcelona",
        "latitude": 41.46518389,
        "longitude": 2.21234597,
        "openHours": "09:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "1198",
        "name": "Parc Josep Maria Anglada Abadal",
        "address": "Parc Josep Maria Anglada Abadal",
        "latitude": 41.92893893,
        "longitude": 2.25384785,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1199",
        "name": "Casal Cívic i Comunitari l'Hospitalet de Llobregat - el Gornal",
        "address": "Av. de Carmen Amaya, s/n",
        "latitude": 41.3526589,
        "longitude": 2.1148902,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1200",
        "name": "Centre cívic Creu Alta",
        "address": "Ctra. de Prats de Lluçanès, 2, 08208 Sabadell, Barcelona",
        "latitude": 41.55581467,
        "longitude": 2.1025735,
        "openHours": "09:00 - 14:00 i 15:30 - 21:00",
        "hasWater": false
      },
      {
        "id": "1201",
        "name": "Museu del Treball i la Industria Viva - MTIV",
        "address": "C. d'Enric Granados, 8, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.53605066,
        "longitude": 2.18012221,
        "openHours": "dc. a dv. 17:00 - 20:00 h | ds. 11:00 - 14:00 i 17:00 - 20:00 | dg. i festius 11:00 - 14:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "1202",
        "name": "Centre cívic - Can Folguera",
        "address": "C. Pablo Ruiz Picasso, 32, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.53125462,
        "longitude": 2.18682903,
        "openHours": "dl. 15:00 - 22:00 | dt. a dv. 09:30 - 12:30 i 15:00 - 22:00 || Juliol: dl. a dj. 15:00 - 22:00 || Agost: dl. a dv. 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1203",
        "name": "Casal Solidaritat Can Pepus",
        "address": "C. Francesc Macià, 104",
        "latitude": 41.44631164,
        "longitude": 2.24048612,
        "openHours": "dl. a dv. 09:00 - 14:00 i 16:00 - 21:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1204",
        "name": "Escola Seat",
        "address": "C. Mecànica, 24 (entrada Pg. Zona Franca, 171 B)",
        "latitude": 41.35988362,
        "longitude": 2.13741209,
        "openHours": "Juliol i Agost: dl. a dv. 17:30 - 20:30 | ds. 17:30 - 20:30 | dg. 17:30 - 20:30 || Setembre: Tancat",
        "hasWater": true
      },
      {
        "id": "1209",
        "name": "Centre cívic i de gent gran Can Castelló",
        "address": "C. Castelló, 1-7",
        "latitude": 41.39910161,
        "longitude": 2.1399632,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 21:00 | ds. 10:00 - 14:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1210",
        "name": "Casal de barri de Vallbona",
        "address": "C. Oristà, 8-10",
        "latitude": 41.46436987,
        "longitude": 2.18593724,
        "openHours": "Juliol i Setembre: dl. a dv. 17:00 - 21:30 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1212",
        "name": "Piscina municipal",
        "address": "Zona esportiva municipal",
        "latitude": 42.05977297,
        "longitude": 2.15315535,
        "openHours": "10:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "1215",
        "name": "Centre cívic Sant Oleguer",
        "address": "C. de Sol i Padrís, 93",
        "latitude": 41.53760993,
        "longitude": 2.11897008,
        "openHours": "09:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1216",
        "name": "Casal Cívic i Comunitari Santa Coloma de Gramenet - Albert Francàs",
        "address": "Rbla. de Sant Sebastià, 46",
        "latitude": 41.4504741,
        "longitude": 1.6350922,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00 | dg. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1217",
        "name": "Biblioteca Collserola-Josep Miracle",
        "address": "Elisa Moragas i Badia, 16-34",
        "latitude": 41.41538958,
        "longitude": 2.10254717,
        "openHours": "Juliol i Setembre: dt. 09:30 - 13:30 i 15:00 - 20:00 | dl., dc., dj. i dv. 15:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1219",
        "name": "Parc Doctor Jordi Sala",
        "address": "Parc Doctor Jordi Sala",
        "latitude": 41.93460225,
        "longitude": 2.24890071,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1220",
        "name": "Casal gent gran plaça major",
        "address": "Pl. Major, s/n",
        "latitude": 41.61695682,
        "longitude": 2.08704093,
        "openHours": "10:00 - 13:00 i 15:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1221",
        "name": "Biblioteca Singuerlin Salvador Cabré",
        "address": "Pl. Sagrada Família, s/n, 08924 Santa Coloma de Gramenet, Barcelona",
        "latitude": 41.45905067,
        "longitude": 2.20600063,
        "openHours": "10:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "1223",
        "name": "Parc de La Ciutadella",
        "address": "Pg. de Picasso, 21",
        "latitude": 41.38826786,
        "longitude": 2.18603665,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "1226",
        "name": "Casal Cívic i Comunitari Igualada - Casal del passeig",
        "address": "Pg. de Mossèn Jacint Verdaguer, 67",
        "latitude": 41.5809838,
        "longitude": 1.6191757,
        "openHours": "dl. a dv. 09:00 - 21:00  | ds. 09:00 - 14:00 i dg. 16:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1227",
        "name": "Casal de gent gran Cotxeres de Sants",
        "address": "Ptge. Fructuós Gelabert, s/n",
        "latitude": 41.37459699,
        "longitude": 2.13639369,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 13:00 i 16:00 - 19:30 | ds. 16:30 - 19:30 || Agost: dl. a dv. 16:30 - 19:30",
        "hasWater": false
      },
      {
        "id": "1228",
        "name": "Piscina municipal",
        "address": "Av. dels Països Catalans, s/n",
        "latitude": 41.6089785,
        "longitude": 2.24282657,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1231",
        "name": "Plaça Marimon Llança",
        "address": "Pl. Marimon Llança",
        "latitude": 41.4681409,
        "longitude": 1.82529677,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1233",
        "name": "Poliesportiu municipal Joaquím Rodríguez",
        "address": "Pg. Fluvial, s/n, 08150 Parets del Vallès",
        "latitude": 41.57094221,
        "longitude": 2.23421414,
        "openHours": "08:00 - 23:00",
        "hasWater": true
      },
      {
        "id": "1234",
        "name": "CCCB, Centre de Cultura Contemporània de Barcelona",
        "address": "C. de Montalegre, 5",
        "latitude": 41.38369789,
        "longitude": 2.16663286,
        "openHours": "Juliol: dl. a dv. 11:00 - 20:00 | ds. 11:00 - 20:00 | dg. 11:00 - 20:00 || Agost: dl. a dv. 11:00 - 20:00 | ds. 09:00 - 21:00 | dg. 09:00 - 21:00 || Setembre: dl. a dv. 09:00 - 21:00 | ds. 09:00 - 21:00 | dg. 09:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "1235",
        "name": "Biblioteca Miquel Martí i Pol",
        "address": "Av. de Barcelona, 83-85",
        "latitude": 41.36917756,
        "longitude": 2.07122523,
        "openHours": "dl., dj. i ds. 10:00 - 14:00 i 15:30 - 20:30 | dt., dc. i dv. 15:30 - 20:30 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1236",
        "name": "Piscina municipal de Vilobí del Penedès",
        "address": "Av. Generalitat, s/n",
        "latitude": 41.38873634,
        "longitude": 1.6644333,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1237",
        "name": "Centre Esportiu Estruch",
        "address": "Av. Pare Andreu de Palma, 9",
        "latitude": 41.32855825,
        "longitude": 2.10384203,
        "openHours": "dl. a dv. 07:15 - 22:30 | ds. 08:00- 20:00 | dg. 08:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1239",
        "name": "Sala polivalent",
        "address": "Sala Polivalent, 08289, Copons, Barcelona",
        "latitude": 41.63631484,
        "longitude": 1.51925496,
        "openHours": "12:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1241",
        "name": "Cèntric - Biblioteca Antonio Martín",
        "address": "Pl. Catalunya, 39-41",
        "latitude": 41.32232149,
        "longitude": 2.09412316,
        "openHours": "dl. 15:00 - 21:00 | dt. a dv. 09:00 - 21:00 | ds. 10:00 - 15:00 || Agost: dl. a dv. 15:30 - 21:00",
        "hasWater": false
      },
      {
        "id": "1242",
        "name": "Casal cultura",
        "address": "C. del Molí, 29, 08775 Torrelavit, Barcelona",
        "latitude": 41.44643573,
        "longitude": 1.72987382,
        "openHours": "16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1243",
        "name": "Creu Roja Vilafranca",
        "address": "C. Eugeni d'Ors, 22",
        "latitude": 41.34378887,
        "longitude": 1.69200547,
        "openHours": "11:30 - 14:30",
        "hasWater": true
      },
      {
        "id": "1245",
        "name": "El Fixu (Espai dels Joves)",
        "address": "C. de Vallirana, 08859 Begues",
        "latitude": 41.33851905,
        "longitude": 1.92060955,
        "openHours": "Fins 02/08: Dc., dj. i dv. 17:00 - 21:00 | Del 26 al 30 agost: dl. a dv. 17:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1246",
        "name": "Biblioteca Torras I Bages",
        "address": "Pl. de l'oli, 20",
        "latitude": 41.34750388,
        "longitude": 1.69580043,
        "openHours": "15:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1247",
        "name": "Centre cultural Santa Eulàlia",
        "address": "Pl. Maria Artigal, s/n",
        "latitude": 41.36801307,
        "longitude": 2.12759323,
        "openHours": "dl. a dv. 09:00 - 20:30 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "1248",
        "name": "Local Social de les Antigues Escoles",
        "address": "Ctra. Igualada a Valls, s/n",
        "latitude": 41.50063309,
        "longitude": 1.52772286,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1249",
        "name": "Biblioteca Joan Coromines",
        "address": "C. Pujades Truch, 1",
        "latitude": 41.48277397,
        "longitude": 2.31561633,
        "openHours": "dl. a dj. 15:00 - 20:30 | dv. 09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1250",
        "name": "Museu Thermalia",
        "address": "Pl. de la Font del Lleó",
        "latitude": 41.63452522,
        "longitude": 2.16222295,
        "openHours": "dt. a ds. 10:00 - 14:00 i 17:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1252",
        "name": "Parc Central",
        "address": "Av. de l' Onze de Setembre, 1-7, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.52896674,
        "longitude": 2.18751247,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1253",
        "name": "Casal Cívic i Comunitari Terrassa - Pla de bonaire",
        "address": "C. de Sabadell, s/n",
        "latitude": 41.582492,
        "longitude": 2.0146285,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1255",
        "name": "Parc Nacions Unides Sud",
        "address": "Av. del Parlament, 32",
        "latitude": 41.58192902,
        "longitude": 2.011985,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1257",
        "name": "L'Hotel - Punt Jove",
        "address": "C. Sant Isidre, 35",
        "latitude": 41.5989415,
        "longitude": 2.02710847,
        "openHours": "16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1259",
        "name": "CC La Guàrdia",
        "address": "C. del Mestre Ramon Camps, 86, 08620 Sant Vicenç dels Horts",
        "latitude": 41.39146118,
        "longitude": 2.00361818,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1260",
        "name": "Biblioteca l'Alzina",
        "address": "Av. Nostra Sra. de Montserrat",
        "latitude": 41.58982203,
        "longitude": 2.17949174,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1262",
        "name": "Vinseum",
        "address": "Pl. de Jaume I, 1",
        "latitude": 41.34676489,
        "longitude": 1.69686795,
        "openHours": "dl. a ds. 10:00 - 19:00 | dg. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1264",
        "name": "Jardins Casa Alegre",
        "address": "C. Cardaire, 19",
        "latitude": 41.56668167,
        "longitude": 2.02562548,
        "openHours": "dl. i dt. 11:00 - 14:00 | dc. a ds. 10:00 - 13:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1265",
        "name": "Casal de gent gran La Capa",
        "address": "Alts Forns, 82-86",
        "latitude": 41.35996129,
        "longitude": 2.14262234,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 13:00 i 16:00 - 19:30 | ds. 16:30 - 19:30 || Agost: dl. a dv. 16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1266",
        "name": "Escola Cervantes",
        "address": "C. Sant Pere Més Baix, 31",
        "latitude": 41.38734447,
        "longitude": 2.17708335,
        "openHours": "Juliol: dl. a dv. 16:30 - 19:30 | ds. 16:30 - 19:30 | dg. 16:30 - 19:30 || Agost: dl. a dv. 11:00 - 14:00 | ds. 11:00 - 14:00 | dg. 11:00 - 14:00 || Setembre: Tancat",
        "hasWater": true
      },
      {
        "id": "1268",
        "name": "Sala de Plens Ajuntament de Dosrius",
        "address": "C. Sant Antoni, 1",
        "latitude": 41.59468696,
        "longitude": 2.40604281,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1269",
        "name": "Piscines del Centre Esportiu Municipal la Bordeta",
        "address": "C. Noguera Pallaresa, 34-42",
        "latitude": 41.37241112,
        "longitude": 2.13962513,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 14:30 | dg. 08:00 - 14:30 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1270",
        "name": "Bosc Soldevila",
        "address": "C. la Font dels Joncs, 2, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.52438733,
        "longitude": 2.18540345,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1271",
        "name": "Biblioteca municipal Can Baró",
        "address": "C.  Sant Salvador, 25, Corbera de Llobregat",
        "latitude": 41.415253,
        "longitude": 1.923217,
        "openHours": "dl. i dc. 10:00 - 13:30 | dt. i dj. 10:00 - 13:30 i 16:00 - 20:00 | dv. 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1274",
        "name": "Parc de Ca n’Oriol, Font de Ca N’Oriol",
        "address": "C. Mallorca, s/n",
        "latitude": 41.49302961,
        "longitude": 2.04072709,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1275",
        "name": "Arxiu Històric de Terrassa",
        "address": "C. Baldrich, 268",
        "latitude": 41.55321212,
        "longitude": 2.01624408,
        "openHours": "dl. a dv. 08:00 - 15:00 || Tancat de l'1 al 15 d'agost",
        "hasWater": false
      },
      {
        "id": "1278",
        "name": "Passatge Sant Marc",
        "address": "Ptge. Sant Marc",
        "latitude": 41.91800765,
        "longitude": 2.2563761,
        "openHours": "Indefinti",
        "hasWater": true
      },
      {
        "id": "1279",
        "name": "CRAI Biblioteca de grau d’Economia i Empresa (Keynes) (UB)",
        "address": "John Maynard Keynes, 1-11",
        "latitude": 41.3864444,
        "longitude": 2.11588573,
        "openHours": "Juliol i Setembre: dl. a dv. 08:30 - 20:30 | ds. 09:30 - 20:30 | dg. 09:30 - 20:30 || Agost: dl. a dv. 09:30 - 20:30 | ds. 09:30 - 20:30 | dg. 09:30 - 20:30",
        "hasWater": true
      },
      {
        "id": "1280",
        "name": "Rubí Forma",
        "address": "Rblt. de Joan Miró, s/n, 08191 Rubí",
        "latitude": 41.48562164,
        "longitude": 2.03004954,
        "openHours": "dl. a dv. 07:00 - 21:00 || Agost: 08:00 - 15:00 || Tancat del 12 al 23 d'agost",
        "hasWater": false
      },
      {
        "id": "1281",
        "name": "Parròquia de Santa Maria de Sants",
        "address": "Pl. Bonet i Moixí, 5",
        "latitude": 41.37449252,
        "longitude": 2.13687579,
        "openHours": "dl., dc. i dv. 09:00 - 13:00 i 17:00 - 20:00 | dt. i dj. 18:00 - 20:00 | ds. 18:30 - 20:00 | dg. 11:30 - 13:00",
        "hasWater": false
      },
      {
        "id": "1282",
        "name": "Jardins de Lluís Companys",
        "address": "Av. Joan XXIII, s/n",
        "latitude": 41.48539044,
        "longitude": 2.3097492,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1283",
        "name": "Biblioteca Salvador Vives Casajuana",
        "address": "C. Creixell, 6",
        "latitude": 41.66554746,
        "longitude": 1.86252388,
        "openHours": "dl., dt. i dj. 15:30 - 20:00 | dc. i dv. 09:30 - 13:30 i 15:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "1284",
        "name": "Espai gent gran El Polvorí",
        "address": "Guadalquivir, 2",
        "latitude": 41.36348665,
        "longitude": 2.14150839,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 13:00 i 16:00 - 19:30 | ds. 16:30 - 19:30 || Agost: dl. a dv. 16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1285",
        "name": "Casal Cívic i Comunitari Vallirana",
        "address": "Av. de l'Esport, s/n",
        "latitude": 41.3855442,
        "longitude": 1.9304982,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1287",
        "name": "Casal de gent gran Can Saladrigas",
        "address": "C. Llull, 214",
        "latitude": 41.40141301,
        "longitude": 2.20458135,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:30 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1290",
        "name": "Biblioteca Montbau-Albert Pérez Baró",
        "address": "Arquitectura, 8",
        "latitude": 41.4291826,
        "longitude": 2.14196952,
        "openHours": "Juliol i Setembre: dc. 09:30 - 13:30 i 15:00 - 20:00 | dl., dt., dj. i dv. 15:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1296",
        "name": "Casal Cívic i Comunitari Sallent - Verge de Fussimanya",
        "address": "C. Serraima, s/n",
        "latitude": 41.8263045,
        "longitude": 1.8921835,
        "openHours": "dl. a dv. 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1297",
        "name": "Sala exposicions Can Puget",
        "address": "Pl. de Dalt Vila, 3",
        "latitude": 42.0012186,
        "longitude": 2.28361007,
        "openHours": "09:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "1299",
        "name": "Poliesportiu municipal",
        "address": "Av. de Girona, 7, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.52887423,
        "longitude": 2.18207275,
        "openHours": "dt. a dv. 08:00 - 00:00 | ds. 08:00 - 22:00 | dg. 08:00 - 15:00 || Juliol: dl. a ds. 08:00 - 22:00 | dg. 08:00 - 15:00 || Agost: dl. a dv. 08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1300",
        "name": "Piscines municipals Pinedes Castellet",
        "address": "C. Joan I",
        "latitude": 41.63509943,
        "longitude": 2.22064327,
        "openHours": "10:30 - 23:00 (piscines fins 19:30)",
        "hasWater": false
      },
      {
        "id": "1301",
        "name": "Casal Cívic i Comunitari Badalona - Pomar 2",
        "address": "Av. de Terrassa, s/n",
        "latitude": 41.4654863,
        "longitude": 2.2453266,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. i dg. 10:00 - 14:30",
        "hasWater": true
      },
      {
        "id": "1302",
        "name": "Jardins de Laura Albéniz",
        "address": "C. Pau Claris, 186",
        "latitude": 41.39659179,
        "longitude": 2.16306046,
        "openHours": "dl. a dv. 10:00 - 22:00 | ds. 10:00 - 22:00 | dg. 10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "1306",
        "name": "Centre cívic Can Llong-Castellarnau",
        "address": "Av. d'Estrasburg, 82, 08206 Sabadell, Barcelona",
        "latitude": 41.56178262,
        "longitude": 2.08315404,
        "openHours": "09:00 - 14:00 i 15:30 - 21:00",
        "hasWater": false
      },
      {
        "id": "1307",
        "name": "Jardins de Cal Recader",
        "address": "Pl. dels estudis, per l'edifici Escoles velles.",
        "latitude": 41.75075335,
        "longitude": 2.12005363,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1309",
        "name": "CEM Can Toda",
        "address": "Ctra. del Carmel, 5",
        "latitude": 41.41538308,
        "longitude": 2.15817199,
        "openHours": "dl. a dv. 06:45 - 22:30 | ds. 07:15 - 21:00 | dg. 07:15 - 15:00",
        "hasWater": true
      },
      {
        "id": "1310",
        "name": "CEM Can Felipa",
        "address": "Pl. Josep M. Huertas Claveria, 1",
        "latitude": 41.40404552,
        "longitude": 2.20140521,
        "openHours": "Juliol i Setembre: dl. a dv. 06:00 - 23:00 | ds. 08:00 - 19:00 | dg. 09:00 - 15:00 || Agost: dl. a dv. 06:00 - 22:00 | ds. 08:00 - 19:00 | dg. 09:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "1311",
        "name": "Piscina municipal",
        "address": "C. de Joaquim Blume, 08262 Callús",
        "latitude": 41.77976658,
        "longitude": 1.78195699,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1312",
        "name": "Casa de la Vila",
        "address": "Pl. de la Vila, 1, 08620 Sant Vicenç dels Horts",
        "latitude": 41.39333434,
        "longitude": 2.00955948,
        "openHours": "08:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1314",
        "name": "Les Cases Dels Metres, Cafeteria",
        "address": "C. Mestre Gregori Montserrat, 4",
        "latitude": 41.63091502,
        "longitude": 2.16425064,
        "openHours": "09:30 - 20:30",
        "hasWater": false
      },
      {
        "id": "1317",
        "name": "Biblioteca el Safareig de Capellades",
        "address": "C. Pilar 2",
        "latitude": 41.52881075,
        "longitude": 1.68374299,
        "openHours": "dll., dc., dj. i dv. 15:30 - 20:30 | dt. 10:00 - 13:00",
        "hasWater": false
      },
      {
        "id": "1319",
        "name": "Carrer Esperança",
        "address": "C. Esperança, s/n",
        "latitude": 41.48024924,
        "longitude": 2.31861691,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1320",
        "name": "Escola Bressol Municipal Pau",
        "address": "C. Muntades, 1",
        "latitude": 41.37670575,
        "longitude": 2.14009854,
        "openHours": "Juliol i Agost: Tancat | ds. 10:30 - 13:00 || Setembre: Tancat | Fins el 14: ds. 10:30 - 13:00",
        "hasWater": true
      },
      {
        "id": "1321",
        "name": "Casal de gent gran Mossèn Clapés",
        "address": "Gran de Sant Andreu, 467",
        "latitude": 41.44283051,
        "longitude": 2.18773401,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:00 i 16:00 - 19:30 | ds. 16:00 - 19:30 | dg. 16:00 - 19:30 || Agost: dl. a dv. 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1322",
        "name": "Casal de la cultura Can Butjosa",
        "address": "C. de la Salut, 50, 08150 Parets del Vallès",
        "latitude": 41.5611312,
        "longitude": 2.21960845,
        "openHours": "15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1323",
        "name": "Centre cívic la Geltrú",
        "address": "Pl. Assumpció Alumnes Obrers, 1",
        "latitude": 41.2256799,
        "longitude": 1.73145865,
        "openHours": "09:30 - 13:00 i 16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1324",
        "name": "Mercat de Sant Antoni",
        "address": "Urgell, 1",
        "latitude": 41.37917981,
        "longitude": 2.16206066,
        "openHours": "Juliol i Setembre: dl. a dv. 6:30 - 23:00 | ds. 08:00 - 22:00 | dg. 07:45 - 14:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1325",
        "name": "Mercat municipal",
        "address": "C. Itàlia, 50",
        "latitude": 41.48244782,
        "longitude": 2.31603505,
        "openHours": "dl., dc., dj. i ds. 07:30 - 14:00 | dt. i dv. 07:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "1327",
        "name": "Biblioteca Fort Pienc",
        "address": "Pl. Del Fort Pienc, 4-5",
        "latitude": 41.39558687,
        "longitude": 2.18246519,
        "openHours": "Juliol i Setembre: dt. i dj. 09:30 - 13:30 i 15:30 - 20:00 | dl. i dc. 15:30 - 20:00 | dv. 09:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1328",
        "name": "Biblioteca municipal de Manlleu",
        "address": "C. del Pont, 16-18 2a planta",
        "latitude": 42.00021113,
        "longitude": 2.285109,
        "openHours": "Matí: dv. 10:00 - 13:30 | Tarda: dl. a dv. 15:30 - 20:00 | ds. i dg. tancat || Vacances del 31 de juliol a 18 d'agost",
        "hasWater": true
      },
      {
        "id": "1329",
        "name": "Piscines municipals d'estiu",
        "address": "C. Guillem de Berguedà, s/n",
        "latitude": 42.09870412,
        "longitude": 1.84863395,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1332",
        "name": "Parc Sant Jaume",
        "address": "Parc Sant Jaume",
        "latitude": 41.92140693,
        "longitude": 2.25822331,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1333",
        "name": "Centre cívic Torre-romeu",
        "address": "Pl. de Montcortès, 1",
        "latitude": 41.54993436,
        "longitude": 2.12547805,
        "openHours": "09:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1334",
        "name": "Espai jove",
        "address": "C. Alzines, 53",
        "latitude": 41.74211329,
        "longitude": 1.80206602,
        "openHours": "dc. i dj. 17:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1335",
        "name": "Piscina municipal",
        "address": "C. de Sant Salvador, 2B, Sant Jordi de Cercs",
        "latitude": 42.14994735,
        "longitude": 1.8584818,
        "openHours": "10:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "1336",
        "name": "Casal de barri Can Portabella",
        "address": "Virgili, 18",
        "latitude": 41.42910399,
        "longitude": 2.19394528,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 14:00 i 16:00 - 21:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1337",
        "name": "Plaça de Santa Rosa",
        "address": "Pl. de Santa Rosa",
        "latitude": 41.49561704,
        "longitude": 2.0373704,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1338",
        "name": "Jardins de la Massana",
        "address": "Felip II, 216",
        "latitude": 41.42707343,
        "longitude": 2.17947355,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1339",
        "name": "Plaça de Can Torres",
        "address": "Pl. de Can Torres",
        "latitude": 41.59518731,
        "longitude": 2.40820921,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1340",
        "name": "Centre Comercial Diagonal Mar",
        "address": "Av. Diagonal, 3",
        "latitude": 41.40967304,
        "longitude": 2.21572999,
        "openHours": "Juliol i Agost: dl. a dv. 09:30 - 22:00 | ds. 09:30 - 22:00 | dg. 12:00 - 20:00 || Setembre: dl. a dv. 09:30 - 22:00 | ds. 09:30 - 22:00 | dg. (fins el 15) 12:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1341",
        "name": "Parc de Cervantes",
        "address": "Av. Diagonal, 706",
        "latitude": 41.38362992,
        "longitude": 2.10460732,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1343",
        "name": "Centre d’Informació del Parc Natural de la Serra de Collserola",
        "address": "Ctra. de l’Església, 92",
        "latitude": 41.41967622,
        "longitude": 2.10123842,
        "openHours": "dl. a dv. 09:30 - 14:30 | ds. 09:30 - 14:30 | dg. 09:30 - 14:30",
        "hasWater": true
      },
      {
        "id": "1344",
        "name": "Biblioteca Canyadó i Casagemes",
        "address": "C. de Jacinto Benavente, 3",
        "latitude": 41.45641459,
        "longitude": 2.25707988,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1346",
        "name": "Piscina d'estiu d'Abrera",
        "address": "Pg. de l'Esglèsia",
        "latitude": 41.51957423,
        "longitude": 1.90278811,
        "openHours": "dl. a dv. 11:00 - 20:00 | ds. i dg. 10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1347",
        "name": "Piscines del Centre Esportiu Municipal Marítim",
        "address": "Pg. Marítim Barceloneta, 33",
        "latitude": 41.38446769,
        "longitude": 2.19486663,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 21:00 | dg. 09:00 - 16:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1348",
        "name": "Parc del Turó de la Peira",
        "address": "Pg. Fabra i Puig, 396",
        "latitude": 41.43289566,
        "longitude": 2.1653004,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "1351",
        "name": "Casa de Cultura",
        "address": "C. Prat de la Riba, 16",
        "latitude": 41.47949016,
        "longitude": 2.32044155,
        "openHours": "dc. a dv. 17:00 - 21:00 | ds. 10:00 - 14:00 i 17:00 - 21:00 | dg. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1352",
        "name": "Piscina municipal de Calaf",
        "address": "Camí de Manresa, 27, 08280 Calaf, Barcelona",
        "latitude": 41.73493059,
        "longitude": 1.52094693,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1353",
        "name": "El Centre de la Platja",
        "address": "Pg. Marítim de la Barceloneta, 25",
        "latitude": 41.3830863,
        "longitude": 2.19447748,
        "openHours": "dt., dc., dj. i dv. 10:00 - 14:00 | ds. 10:00 - 14:00 | dg. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1354",
        "name": "Parc de la Riera Seca",
        "address": "Parc Riera Seca, 24, 08130 La Florida - Santa Perpètua de Mogoda",
        "latitude": 41.51626043,
        "longitude": 2.18909862,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1355",
        "name": "Casal de barri Transformadors",
        "address": "Ausias March, 60",
        "latitude": 41.39343528,
        "longitude": 2.17858667,
        "openHours": "Juliol: dl. a dv. 16:00 - 21:00 || Agost: Tancat || Setembre: dl. a dv. 16:00 - 21:00 | ds. 17:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "1356",
        "name": "Casal Cívic i Comunitari Les Franqueses del Vallès",
        "address": "Av. de Santa Eulàlia, 7",
        "latitude": 41.62887483,
        "longitude": 2.29599608,
        "openHours": "Juliol: dl. a dv. 09:00 - 14:00 i 15:00 - 21:00 | ds. 10:00 - 14:00 i 15:00 - 21:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1358",
        "name": "Casal de Cultura",
        "address": "C. Pere Aldavert, 4",
        "latitude": 41.59949061,
        "longitude": 2.02823356,
        "openHours": "09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1361",
        "name": "Centre d'arts Santa Mònica",
        "address": "La Rambla, 7",
        "latitude": 41.37751204,
        "longitude": 2.17582404,
        "openHours": "dt. a dv. 11:00 - 20:30 | ds. 11:00 - 20:30 | dg. i festius 11:00 - 20:30",
        "hasWater": false
      },
      {
        "id": "1363",
        "name": "Jardins de Joan  Brossa",
        "address": "Pl. Dante, 9999",
        "latitude": 41.36843891,
        "longitude": 2.16508002,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "1364",
        "name": "Parc del Guinardó",
        "address": "Garriga i Roca, 1-13",
        "latitude": 41.42015251,
        "longitude": 2.16686107,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1365",
        "name": "Mercat municipal",
        "address": "Pl. Catalunya, 3",
        "latitude": 41.543082,
        "longitude": 1.89350108,
        "openHours": "dl. i dc. 08:30 - 14:00 | dt., dj. i dv. 08:30 - 14:00 i 18:00 - 20:30 | ds. 08:30 - 14:00",
        "hasWater": true
      },
      {
        "id": "1368",
        "name": "Casal Cívic i Comunitari Sant Joan de Vilatorrada",
        "address": "Pg. de Gallifa, 8",
        "latitude": 41.743621,
        "longitude": 1.5182089,
        "openHours": "dl. a dv. 09:00 - 13:30 i 15:00 - 21:00 | dg. 10:00 - 13:30 i 15:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "1372",
        "name": "Turó Park",
        "address": "Av. Pau Casals, 19",
        "latitude": 41.39472794,
        "longitude": 2.14069294,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "1373",
        "name": "Casal Cívic i Comunitari Sant Boi de Llobregat - Camps blancs",
        "address": "Pl. Euskadi, s/n",
        "latitude": 41.3373273,
        "longitude": 2.0319762,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1376",
        "name": "Centre cívic Pla d'en Boet",
        "address": "C. Juan Sebastián Elcano, 6",
        "latitude": 41.53612965,
        "longitude": 2.43536893,
        "openHours": "09:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "1378",
        "name": "Biblioteca Joan Miró",
        "address": "Vilamarí, 61",
        "latitude": 41.37884792,
        "longitude": 2.14924834,
        "openHours": "Juliol i Setembre: dt., dc. i dj. 09:30 - 13:30 i 15:30 - 20:00 | dl. i dv. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1380",
        "name": "Casal de barri Torre de La Sagrera",
        "address": "Berenguer de Palou, 64",
        "latitude": 41.4238535,
        "longitude": 2.19203766,
        "openHours": "Juliol: dl. a dv. 16:30 - 21:00 || Agost: Tancat || Setembre: dl. a dv. 09:30 - 14:00 i 16:00 - 21:00 | Des del 24: ds. 09:30 - 14:00 i 16:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "1384",
        "name": "Centre cívic La Fàbrica",
        "address": "Camí del Gual, s/n",
        "latitude": 41.63886804,
        "longitude": 2.23740177,
        "openHours": "dl. a dv. 16:30 - 21:00 || Tancat del 29/07 - 26/08",
        "hasWater": true
      },
      {
        "id": "1387",
        "name": "Centre cívic Ca n'Amiguet",
        "address": "Via Sant Oleguer, 20",
        "latitude": 41.52463092,
        "longitude": 2.1240886,
        "openHours": "Juliol i setembre: dl. a dv. 8:00 - 22:00 | ds. 9:00 - 1400 i 16:00 - 21:00 || Tancat 5 a 27 d'Agost",
        "hasWater": true
      },
      {
        "id": "1388",
        "name": "Piscina del Centre Esportiu Municipal Aiguajoc Borrell",
        "address": "C. Compte Borrell, 21-33",
        "latitude": 41.3763752,
        "longitude": 2.16374747,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 22:00 | ds. 08:00 - 21:00 | dg. 08:00 - 15:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1389",
        "name": "Biblioteca municipal Mestre Martí Tauler",
        "address": "C. d'Aribau, 5, 08191 Rubí",
        "latitude": 41.49293502,
        "longitude": 2.03632107,
        "openHours": "dl., dt. i dj. 15:30 - 20:30 | dc. 10:00 - 14:00 i 15:30 - 20:30 | dv. 10:00 - 14:00 || Tancat del 12 al 18 d'agost",
        "hasWater": true
      },
      {
        "id": "1390",
        "name": "Facultat de Química. Vestíbul de les aules generals 101-105.",
        "address": "C. Martí i Franquès, 1-11",
        "latitude": 41.38506611,
        "longitude": 2.11790209,
        "openHours": "Juliol i Setembre: dl. a dv. 08:00 - 20:45 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1392",
        "name": "Piscina municipal",
        "address": "C. Folquer a Jorba, s/n, Copons",
        "latitude": 41.63678861,
        "longitude": 1.51968407,
        "openHours": "11:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1397",
        "name": "Casal de gent gran Sant Genís",
        "address": "Naïm, 10",
        "latitude": 41.4260331,
        "longitude": 2.13792645,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 14:00 i 15:30 - 20:00 | ds. 16:30 - 20:30 | dg. 16:00 - 20:00 || Agost: dl. a dv. 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1399",
        "name": "Casal cívic Can Boada",
        "address": "C. de Joan d'Àustria, 11",
        "latitude": 41.56927469,
        "longitude": 2.0011234,
        "openHours": "dl. a dv. 15:00 - 21:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "1400",
        "name": "Casa Mestre",
        "address": "C. Major, 178, 08759 Vallirana - Barcelona",
        "latitude": 41.39029606,
        "longitude": 1.9370293,
        "openHours": "dl. a dv. 08:30 - 14:30",
        "hasWater": true
      },
      {
        "id": "1401",
        "name": "Seu del Districte",
        "address": "Pl. de Vicenç Martorell, 6",
        "latitude": 41.38396259,
        "longitude": 2.16930995,
        "openHours": "Juliol i Setembre: dl. a dv. 08:00 - 19:30 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1403",
        "name": "Casal Cal Jardiner",
        "address": "C. Montcau, s/n, 08150 Parets del Vallès",
        "latitude": 41.57021131,
        "longitude": 2.22284051,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1406",
        "name": "Mercat de Poble Nou-Unió",
        "address": "Pl. Unió, 25",
        "latitude": 41.40099505,
        "longitude": 2.20542266,
        "openHours": "Juliol i Setembre: dl. 08:00 - 14:30 | dt. a dj. 08:30 - 14:00 i 17:00 - 20:30 | dv. 08:30 - 20:30 | ds. 08:30 - 21:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1409",
        "name": "Biblioteca Esquerra de l'Eixample - Agustí Centelles",
        "address": "Comte d’Urgell, 145-147",
        "latitude": 41.38689519,
        "longitude": 2.15204983,
        "openHours": "Juliol: dl., dt., dc. i dj. 09:30 - 13:30 i 15:30 - 20:30 | dv. 09:30 - 20:30 | Sala d'estudi: dl. a dj. 20:30 - 00:00 | ds. 10:00 - 14:00 | Sala d'estudi: 16:00 - 20:00 | dg. Sala d'estudi: 10:00 - 14:00 || Agost: dl., dt., dc. i dj. 09:30 - 13:30 i 15:30 - 20:30 | dv. 09:30 - 20:30 | Sala d'estudi: dl. a dj. 20:30 - 00:00 | ds. 10:00 - 14:00 | Sala d'estudi: 16:00 - 20:00 | dg. Sala d'estudi: 16:00 - 20:00 || Setembre: dl., dt., dc. i dj. 09:30 - 13:30 i 15:30 - 20:30 | dv. 09:30 - 20:30 | Sala d'estudi: dl. a dj. 20:30 - 00:00 | ds. 10:00 - 14:00 | dg. Sala d'estudi: 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1410",
        "name": "Casal Cívic i Comunitari Cornellà de Llobregat - Sant Ildefons",
        "address": "C. d'Osona, s/n",
        "latitude": 41.365424,
        "longitude": 2.077725,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1411",
        "name": "Centre social Pinedes Armengol",
        "address": "C. Font de l'Armengol, s/n",
        "latitude": 41.51613824,
        "longitude": 1.6198034,
        "openHours": "10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1412",
        "name": "Centre cívic Vil.la Urania",
        "address": "C. Saragossa, 29",
        "latitude": 41.40150652,
        "longitude": 2.14988959,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 22:00 | ds. 10:00 - 14:00 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1414",
        "name": "Biblioteca municipal Joan Petit i Aguilar",
        "address": "Pl. Josep Umbert Ventura, 3, 08182 Sant Feliu de Codines, Barcelona",
        "latitude": 41.68894231,
        "longitude": 2.16442913,
        "openHours": "09:30 - 13:30",
        "hasWater": true
      },
      {
        "id": "1417",
        "name": "Piscina d'estiu municipal",
        "address": "Pg. Sant Jeroni, s/n",
        "latitude": 41.44903113,
        "longitude": 1.69869582,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1418",
        "name": "Centre municipal de Vela",
        "address": "Pg. de la Platja, 3",
        "latitude": 41.28795166,
        "longitude": 2.10581123,
        "openHours": "08:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1420",
        "name": "Casal",
        "address": "Pl. d'Europa, s/n",
        "latitude": 41.44978098,
        "longitude": 1.90003081,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1421",
        "name": "Casal de la gent gran Pau Casals",
        "address": "C. Pau Casals, 17, 08870 Sitges, Barcelona",
        "latitude": 41.24073838,
        "longitude": 1.80722785,
        "openHours": "dl. a dv. 10:00 - 13:00 i 16:00 - 20:00 || Tancat per vacances la 2a quinzena d'agost",
        "hasWater": true
      },
      {
        "id": "1422",
        "name": "Centre cívic - La Florida",
        "address": "Av. Set, 20, 08130 La Florida - Santa Perpètua de Mogoda",
        "latitude": 41.51960611,
        "longitude": 2.1904094,
        "openHours": "dl. a dv. 15:00 - 22:00 || Juliol: dl. a dj. 15:00 - 22:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "1423",
        "name": "Casal de gent gran Sant Cristòfol",
        "address": "Bronze, 5",
        "latitude": 41.35799871,
        "longitude": 2.13518092,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 13:00 i 16:00 - 19:30 | ds. 16:30 - 19:30 || Agost: dl. a dv. 16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1424",
        "name": "Mercat de Vall d'Hebron",
        "address": "Pg. Vall d'Hebron, 130-134",
        "latitude": 41.42403516,
        "longitude": 2.14243938,
        "openHours": "Juliol i Setembre: dl. a dj. 07:30 - 14:00 | dv. 07:30 - 20:00 | ds. 07:30 - 15:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1426",
        "name": "Casal de joves la Kampana",
        "address": "Pl. Icària, s/n",
        "latitude": 41.7222968,
        "longitude": 1.82291715,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1428",
        "name": "Casal Montserratina",
        "address": "Pl. Constitució, 4",
        "latitude": 41.32102285,
        "longitude": 2.01088807,
        "openHours": "dl. a dv. 09:00 - 14:00 i 16:00 - 22:00 | ds. 10:00 - 13:00 i 16:00 - 22:00 | dg. 10:00 - 13:00",
        "hasWater": true
      },
      {
        "id": "1429",
        "name": "Biblioteca de Caldes de Montbui",
        "address": "C. de Santa Teresa, 3-5",
        "latitude": 41.62956185,
        "longitude": 2.16560755,
        "openHours": "dl. a dv. 15:30 - 20:30 || Tancat del 5 al 16 d'agost",
        "hasWater": false
      },
      {
        "id": "1430",
        "name": "Bar de Can Planoles",
        "address": "C. Ramon Pujols i Caveras, 42",
        "latitude": 41.9819135,
        "longitude": 2.31149047,
        "openHours": "dl. a dv. 8:30 - 20:00 | ds. i dg. 8:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "1432",
        "name": "Piscines del Centre Esportiu Municipal Vintró - Joan Alentorn",
        "address": "C. Consell de Cent, 623-627",
        "latitude": 41.40665495,
        "longitude": 2.18627485,
        "openHours": "Juliol: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:00 | dg. 09:00 - 15:00 || Agost: dl. a dv. 07:00 - 23:00 | ds. 09:00 - 15:00 | dg. 09:00 - 15:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1433",
        "name": "Casal Cívic i Comunitari Terrassa - Sant llorenç",
        "address": "C. de Montcau, 15",
        "latitude": 41.5799891,
        "longitude": 2.0119174,
        "openHours": "dl. a dv. 09:00 - 21:00 i dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1435",
        "name": "Jardins de les Nacions",
        "address": "C. Can Mandri, 2",
        "latitude": 41.48763875,
        "longitude": 2.30891485,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1436",
        "name": "Centre cívic Zona Nord",
        "address": "C. de Vallcivera, 14",
        "latitude": 41.46067779,
        "longitude": 2.17834576,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 14:00 i 16:00 - 21:00 | ds. 9:30 - 14:00  i 16:00 - 21:00 || Agost: dl. a dv. 16:00 - 21:00 | de l'1 al 20 d'agost",
        "hasWater": false
      },
      {
        "id": "1439",
        "name": "Casa de l'Aigua de Trinitat Nova",
        "address": "C. Garbí, 2",
        "latitude": 41.45358873,
        "longitude": 2.18754418,
        "openHours": "Juliol i Setembre: dt. i dj. 09:00 - 14:30 i 15:00 - 19:00 | dv. 09:00 - 14:30 | ds. 10:00 - 14:00 | dg. (un al mes) 10:00 - 14:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1440",
        "name": "Casal Cívic i Comunitari Barcelona - Guineueta",
        "address": "C. de la Guineueta, 19",
        "latitude": 41.4411241,
        "longitude": 2.1627478,
        "openHours": "dl. a dv. 09:00 - 14:00 i 15:00 - 21:00 | dg. 10:00 - 13:30 i 15:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "1442",
        "name": "CEM Claror",
        "address": "C. Sardenya, 333",
        "latitude": 41.40447009,
        "longitude": 2.17099699,
        "openHours": "Juliol i Setembre: dl. a dv. 07:00 - 23:00 | ds. 08:30 - 15:30 | dg. 09:00 - 15:30 || Agost: dl. a dv. 07:00 - 23:00 | ds. 09:00 - 15:30",
        "hasWater": true
      },
      {
        "id": "1444",
        "name": "Piscines del Centre Esportiu Municipal Can Ricart",
        "address": "C. St. Oleguer, 10",
        "latitude": 41.37727787,
        "longitude": 2.17092258,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 22:00 | ds. 09:00 - 20:00 | dg. 09:00 - 14:30 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1445",
        "name": "Parc per la Pau i la Natura (zona de pollancres)",
        "address": "C. de Marconi, 18",
        "latitude": 41.48401329,
        "longitude": 2.03695711,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1446",
        "name": "Jardins de Palau de Pedralbes",
        "address": "Av. Diagonal, 686",
        "latitude": 41.38751861,
        "longitude": 2.1187924,
        "openHours": "dl. a dv. 10:00 - 21:00 | ds. 10:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "1452",
        "name": "Biblioteca Trinitat Vella - José Barbero",
        "address": "Galícia, 16",
        "latitude": 41.44931381,
        "longitude": 2.19076516,
        "openHours": "Juliol i Setembre: dt., dc. i dj. 09:30 - 13:30 i 15:30 - 20:00 | dl. i dv. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1453",
        "name": "Fundació Privada Enllaç",
        "address": "C. Rosselló, 328",
        "latitude": 41.40206202,
        "longitude": 2.16919675,
        "openHours": "dl. a dv. 16:00 - 20:00 | ds. 17:30 - 20:30 | dg. 17:30 - 20:30",
        "hasWater": true
      },
      {
        "id": "1454",
        "name": "Biblioteca Central (BCT)",
        "address": "Pg. de les lletres, 1",
        "latitude": 41.56909435,
        "longitude": 2.00992711,
        "openHours": "dl. a dv. 09:30 - 14:00 i 15:30 - 20:00 | ds. 09:30 - 14:00",
        "hasWater": false
      },
      {
        "id": "1455",
        "name": "Serveis a les Persones",
        "address": "C. Torrent de Vallbona, 75",
        "latitude": 41.49783843,
        "longitude": 2.29292591,
        "openHours": "dl. a dv. 09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1456",
        "name": "Museu del Disseny de Barcelona - Dhub",
        "address": "Pl. De les Glòries, 37- 38",
        "latitude": 41.40256658,
        "longitude": 2.18803397,
        "openHours": "Juliol: dl. 15:30 - 21:00 | dt. a dg. 09:00 - 21:00 || Agost: dt. a dg. 09:00 - 21:00 || Setembre: dl. 15:00 - 21:00 | dt. a dg. 09:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "1457",
        "name": "Mercat municipal de la Florida",
        "address": "Av. Primavera, 71",
        "latitude": 41.37029406,
        "longitude": 2.10790048,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1458",
        "name": "Parc de Tesanj",
        "address": "C. de Ramon Casas, s/n, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.53392186,
        "longitude": 2.17629017,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1459",
        "name": "Parc Santa Clara Vella",
        "address": "Parc Santa Clara Vella",
        "latitude": 41.93380465,
        "longitude": 2.25942849,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1460",
        "name": "Complex esportiu Sant Oleguer",
        "address": "Camí de Can Quadres, 179",
        "latitude": 41.53905196,
        "longitude": 2.12591796,
        "openHours": "10:00 - 19:30",
        "hasWater": false
      },
      {
        "id": "1461",
        "name": "Piscines del Centre Esportiu Municipal Bac de Roda",
        "address": "Rbla. Guipúscoa, 25",
        "latitude": 41.41435005,
        "longitude": 2.19407269,
        "openHours": "Juliol i Agost: dl. a dv. 10:00 - 20:00 | ds. 10:00 - 20:00 | dg. 10:00 - 20:00 || Setembre: dl. a dv. 11:00 - 15:00 | ds. 10:00 - 16:00 | dg. 10:00 - 16:00",
        "hasWater": false
      },
      {
        "id": "1463",
        "name": "Parc Fèlix Macià Bonaplata",
        "address": "Parc Fèlix Macià Bonaplata",
        "latitude": 41.93060046,
        "longitude": 2.26186938,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1464",
        "name": "Biblioteca del Fondo",
        "address": "C. de Massenet, 28, 08922 Santa Coloma de Gramenet, Barcelona",
        "latitude": 41.44950379,
        "longitude": 2.21794857,
        "openHours": "10:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "1465",
        "name": "Casal de cultura - Biblioteca Sibil·la Durfort",
        "address": "Pg. Mansuet, 9",
        "latitude": 41.56848695,
        "longitude": 1.82942919,
        "openHours": "dl. a ds. 10:00 - 14:00 i 17:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "1466",
        "name": "Casal Cívic i Comunitari Manresa - Pare Ignasi Puig",
        "address": "Grup d'Habitatges El Xup, s/n",
        "latitude": 41.7259263,
        "longitude": 1.801194,
        "openHours": "dl. a dv. 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1467",
        "name": "Parc de la Font Florida",
        "address": "G. Via de les Corts Catalanes, 196",
        "latitude": 41.36682716,
        "longitude": 2.14107545,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1468",
        "name": "Museu Arxiu Tomàs Balvey",
        "address": "C. Doctor Daurella, 1",
        "latitude": 41.63792548,
        "longitude": 2.35487785,
        "openHours": "dc. a ds. 10:00 - 14:00 i 16:00 - 19:00 | dg. i festius 10:00 - 14:00 || Tancat del 17 d’agost al 6 de setembre",
        "hasWater": true
      },
      {
        "id": "1470",
        "name": "Jardins de l'Espai Muriel Casals",
        "address": "C. Jaume Balmes, 51",
        "latitude": 41.84720338,
        "longitude": 2.22199115,
        "openHours": "dl. a dv. 09:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1471",
        "name": "Biblioteca Joana Raspall i Juanola",
        "address": "C. Pau Casals, 41",
        "latitude": 41.67403588,
        "longitude": 2.40262079,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1473",
        "name": "Espai polivalent La Vinya",
        "address": "Trav. de Carrencà, 8",
        "latitude": 41.52813562,
        "longitude": 2.22946591,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1475",
        "name": "Pista poliesportiva coberta",
        "address": "Zona esportiva del nucli de Sant Martí d'Albars",
        "latitude": 42.02841322,
        "longitude": 2.07383373,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1476",
        "name": "Casal Cívic i Comunitari Sant Vicenç dels Horts",
        "address": "C. Albacete, 12-18",
        "latitude": 41.4006583,
        "longitude": 1.9993014,
        "openHours": "dl. a dv. 09:00 - 13:30 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1477",
        "name": "Casal Cívic i Comunitari Mollet del Vallès",
        "address": "Rbla. de Balmes, 2",
        "latitude": 41.5372812,
        "longitude": 2.2099815,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1478",
        "name": "Biblioteca Poblenou-Manuel Arranz",
        "address": "Joncar, 35",
        "latitude": 41.40140464,
        "longitude": 2.20454317,
        "openHours": "dt., dc. i dj. 09:30 - 13:30 i 15:30 - 20:00 | dl. i dv. 15:30 - 20:00 | Sala d'estudi: dl. a dj. 20:30 - 00:00",
        "hasWater": false
      },
      {
        "id": "1480",
        "name": "Piscina municipal",
        "address": "C. Pedraforca, s/n",
        "latitude": 41.78662065,
        "longitude": 1.97851754,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1481",
        "name": "Jocs d'aigua platja de la balena",
        "address": "C. Prat de la Riba, 13",
        "latitude": 41.61218561,
        "longitude": 2.09092253,
        "openHours": "09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1483",
        "name": "Teatre Borgonyà",
        "address": "C. Borgonyà",
        "latitude": 42.06501193,
        "longitude": 2.24275916,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1486",
        "name": "Biblioteca municipal Enric Miralles",
        "address": "Parc de les, Trav. de les Esplanes, s/n",
        "latitude": 41.67099881,
        "longitude": 2.7527407,
        "openHours": "16:00 -  20:00",
        "hasWater": false
      },
      {
        "id": "1488",
        "name": "Biblioteca Joan Oliva",
        "address": "Pl. de la Vila, 13",
        "latitude": 41.22455847,
        "longitude": 1.7255597,
        "openHours": "09:00 - 14:00 i 16:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "1493",
        "name": "Casal de gent gran Verneda Alta",
        "address": "C. Binèfar, 16",
        "latitude": 41.42548477,
        "longitude": 2.20473641,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 13:30 i 16:00 - 20:00 || Agost: dl. a dv. 10:00 - 13:00",
        "hasWater": true
      },
      {
        "id": "1494",
        "name": "Casal Cívic i Comunitari Terrassa - la Maurina",
        "address": "C. de Núria, 175 (cant. Franc Comtat)",
        "latitude": 41.5641447,
        "longitude": 1.9770783,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1496",
        "name": "Centre cívic Nord",
        "address": "C. Sant Martí de Tous, 8",
        "latitude": 41.58842166,
        "longitude": 1.617245,
        "openHours": "09:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1497",
        "name": "Biblioteca Nord",
        "address": "Rda. de Navacerrada, 60, 08207 Sabadell, Barcelona",
        "latitude": 41.57099445,
        "longitude": 2.09143437,
        "openHours": "9:30 - 14:30 i 15:30 - 20:30",
        "hasWater": false
      },
      {
        "id": "1498",
        "name": "Jocs d’aigua",
        "address": "Pl. Parc de l´Estatut, 08640 Olesa de Montserrat, Barcelona",
        "latitude": 41.53951825,
        "longitude": 1.89434553,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1501",
        "name": "Parc de Can Fatjó (àrees carrer Topazi, pineda amb una font).",
        "address": "Parc de Can Fatjó",
        "latitude": 41.49148982,
        "longitude": 2.02554107,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1503",
        "name": "Casal de la gent gran",
        "address": "C. Pau Claris, 36",
        "latitude": 41.42545233,
        "longitude": 1.99756466,
        "openHours": "dl. a dv. 10:00 - 13:00 i 15:00 - 19:30 | ds. i dg. 15:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "1504",
        "name": "Complex Poliesportiu municipal",
        "address": "Ronda dels Esports, s/n",
        "latitude": 41.69526099,
        "longitude": 2.16579226,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1505",
        "name": "Casal Cívic i Comunitari Rubí",
        "address": "C. de Magallanes, 60",
        "latitude": 41.4899118,
        "longitude": 2.0330825,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1507",
        "name": "Plaça de l'Esport",
        "address": "Pl. de l'Esport",
        "latitude": 41.51958417,
        "longitude": 2.12232872,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1509",
        "name": "Parc Salvador Espriu",
        "address": "Av. Ciutadella, s/n",
        "latitude": 41.47798127,
        "longitude": 2.27174961,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1511",
        "name": "Biblioteca",
        "address": "Av. Constitució, 24",
        "latitude": 41.4495816,
        "longitude": 1.96723981,
        "openHours": "dl. a dv. 15:00 - 20:30",
        "hasWater": false
      },
      {
        "id": "1513",
        "name": "Piscina Parc dels Torrents",
        "address": "Torrent d'en Farré (rampes d'accés des de pl. Catalunya i des del Jardí del Mirador)",
        "latitude": 41.37526011,
        "longitude": 2.09068618,
        "openHours": "dl. a dg. 11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1515",
        "name": "Jardins de Can Costa",
        "address": "Ctra. de Balenyà, 101",
        "latitude": 41.87104716,
        "longitude": 2.28466031,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1517",
        "name": "Parc Vallmora",
        "address": "C. Montevideo, 56",
        "latitude": 41.48492496,
        "longitude": 2.31496159,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1519",
        "name": "Parc de l'Alhambra",
        "address": "C. de l'Alhambra, 22",
        "latitude": 41.3629554,
        "longitude": 2.13062802,
        "openHours": "08:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "1520",
        "name": "Jardins de Vil·la Amèlia",
        "address": "Eduardo Conde, 22",
        "latitude": 41.3926334,
        "longitude": 2.12274038,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "1521",
        "name": "Casal Cívic i Comunitari Barcelona - Verdum",
        "address": "C. de Luz Casanova, 8-10",
        "latitude": 41.4432775,
        "longitude": 2.1724863,
        "openHours": "dl. a dv. 09:00 - 21:30",
        "hasWater": true
      },
      {
        "id": "1523",
        "name": "Mercat de Ciutat Meridiana",
        "address": "C. Costabona, 4",
        "latitude": 41.46169236,
        "longitude": 2.17778804,
        "openHours": "Juliol i Setembre: dl. a dj. 07:30 - 14:40 | dv. 07:30 - 19:00 | ds. 07:30 - 14:40 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1524",
        "name": "Casa del Mallol",
        "address": "C. del Mallol, 6",
        "latitude": 42.01703149,
        "longitude": 2.23588554,
        "openHours": "dl. a dv. 17:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1525",
        "name": "CEM Les Corts",
        "address": "Trav. Les Corts, 252-254",
        "latitude": 41.38540931,
        "longitude": 2.13359787,
        "openHours": "dl. a dv. 06:30 - 23:00 | ds. 08:00 - 20:00 | dg. 08:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1526",
        "name": "Biblioteca Bon Pastor",
        "address": "Estadella, 64",
        "latitude": 41.4351953,
        "longitude": 2.20467654,
        "openHours": "Juliol: dt. i dj. 09:30 - 13:30 i 15:00 - 20:00 | dl. i dv. 15:00 - 20:00 | dc. 09:30 - 20:00 || Agost: Tancat || Setembre: dt i dj. 09:30 - 13:30 i 15:00 - 20:00 | dl i dv. 15:00 - 20:00 | dc. 09:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "1527",
        "name": "Casal de gent gran La Benefica",
        "address": "C. Sant Crist, 2",
        "latitude": 41.507288,
        "longitude": 2.34369976,
        "openHours": "laborables 15:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1528",
        "name": "Centre cívic Navas",
        "address": "Ptge. Dr. Torent, 1",
        "latitude": 41.4169404,
        "longitude": 2.18493168,
        "openHours": "Juliol i Setembre: dl. a dv. 09:30 - 14:30 i 16:00 - 21:30 | ds. 10:00 - 14:00 i 16:00 - 20:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1529",
        "name": "Parc de Vallparadís",
        "address": "Jardí de Vallparadís",
        "latitude": 41.56561426,
        "longitude": 2.01862902,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1537",
        "name": "Centre cívic Joan Amades",
        "address": "C. Sant Blai, 14",
        "latitude": 41.72314004,
        "longitude": 1.83872346,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1539",
        "name": "Mercat de Clot",
        "address": "Pl. del Mercat, 26",
        "latitude": 41.40758768,
        "longitude": 2.18863299,
        "openHours": "Juliol i Setembre: dl. 08:00 - 14:00 | dt. a dj. 07:00 - 14:00 i 17:00 - 20:00 | dv. 07:00 - 20:00 | ds. 07:00 - 15:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1541",
        "name": "Casal Cívic i Comunitari Barcelona - Barceloneta",
        "address": "C. del Baluard, 28",
        "latitude": 41.3805174,
        "longitude": 2.1842103,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1542",
        "name": "Casal Cívic i Comunitari Barcelona - Verdum - Artesania",
        "address": "C. d'Artesania, 96",
        "latitude": 41.4426926,
        "longitude": 2.1697917,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1543",
        "name": "Parc de Nelson Mandela",
        "address": "C. Migjorn, 67 A",
        "latitude": 41.45915015,
        "longitude": 2.2393151,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1546",
        "name": "Complex Aquàtic (hall)",
        "address": "C. Antic de Sant Martí, 12",
        "latitude": 41.34832743,
        "longitude": 1.68340326,
        "openHours": "dl. a ds. 09:00 - 20:00 | dg. i festius 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1547",
        "name": "Biblioteca Marquès de Remisa",
        "address": "C. de la Vinya, 2",
        "latitude": 42.01551748,
        "longitude": 2.23612432,
        "openHours": "15:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1548",
        "name": "Centre cívic Can Basté",
        "address": "Pg. Fabra i Puig",
        "latitude": 41.43048701,
        "longitude": 2.17323305,
        "openHours": "Juliol i Setembre: dl. 16:00 - 22:00 | dt. a dv. 09:30 - 13:30 i 16:00 - 22:00 | ds. 10:30 - 13:30 i 16:30 - 20:30 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1549",
        "name": "Casal cívic Francisca Redondo",
        "address": "Pl. de la Maurina, 2",
        "latitude": 41.56179671,
        "longitude": 1.99420429,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00- 14:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "1550",
        "name": "Parc Taulí",
        "address": "C. del Vidal",
        "latitude": 41.55646607,
        "longitude": 2.11228518,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1552",
        "name": "Biblioteca de la Facultat de Nàutica de Barcelona (UPC)",
        "address": "Pla de Palau, 18",
        "latitude": 41.38235227,
        "longitude": 2.18451461,
        "openHours": "Juliol: dl. a dv. 09:00 - 14:00 || Agost: Tancat || Setembre: Del 2-6: dl. a dv. 09:00 - 14:00 | Després: dl. a dj. 09:00 - 19:30 | dv. 09:00 - 17:00",
        "hasWater": false
      },
      {
        "id": "1553",
        "name": "Casal de barri Congrés Indians",
        "address": "C. Manigua, 25-35",
        "latitude": 41.42398914,
        "longitude": 2.1794116,
        "openHours": "Juliol: dl. a dv. 09:30 - 13:30 i 16:00 - 21:00 | ds. 10:00 - 14:00 i 16:00 - 21:00 || Agost: dl. a dv.  16:00 - 20:00 || Setembre: dl. a dv. 09:30 - 13:30 i 16:00 - 21:00 | ds. 09:30 - 13:30 i 16:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "1555",
        "name": "Ajuntament de Santa Coloma de Cervelló",
        "address": "C. Pau Casals, 26",
        "latitude": 41.3688659,
        "longitude": 2.01627984,
        "openHours": "08:30 - 18:00",
        "hasWater": true
      },
      {
        "id": "1556",
        "name": "Parc de Monterols",
        "address": "C. Muntaner, 450",
        "latitude": 41.40238982,
        "longitude": 2.14069074,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "1559",
        "name": "Piscina municipal dels Prats de Rei",
        "address": "C. Països Catalans, s/n",
        "latitude": 41.70682065,
        "longitude": 1.54518758,
        "openHours": "12:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1560",
        "name": "Piscina municipal Pas Blau",
        "address": "C. Josep Aguilera, 4",
        "latitude": 41.55162598,
        "longitude": 1.67937527,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1562",
        "name": "Casal de gent gran Ocata",
        "address": "C. Jaume I, 121",
        "latitude": 41.48230652,
        "longitude": 2.3248057,
        "openHours": "dl. a dv. 10:00 - 12:30 i 16:30 - 19:30 | dg. 10:00 - 12:30",
        "hasWater": true
      },
      {
        "id": "1563",
        "name": "Ajuntament de Gurb",
        "address": "Mas l'Esperança, s/n",
        "latitude": 41.94011202,
        "longitude": 2.24386005,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1566",
        "name": "Institut Català de la Salut",
        "address": "G. Via de les Corts Catalanes, 587",
        "latitude": 41.38753742,
        "longitude": 2.1652292,
        "openHours": "dl. a dv. 09:00 - 17:00",
        "hasWater": false
      },
      {
        "id": "1567",
        "name": "Plaça de l’Aragó",
        "address": "Pl. de l’Aragó",
        "latitude": 41.49640732,
        "longitude": 2.04078548,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1568",
        "name": "Biblioteca Cal Gallifa",
        "address": "Pg. Gallifa, 1",
        "latitude": 41.74398818,
        "longitude": 1.80717402,
        "openHours": "dl., dt. i dc. 16:00 - 20:30",
        "hasWater": false
      },
      {
        "id": "1569",
        "name": "Ajuntament de l'Ametlla del Vallès",
        "address": "Pl. Ajuntament, 1",
        "latitude": 41.66955886,
        "longitude": 2.26142753,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1574",
        "name": "Parc Horta de’n Pau",
        "address": "Parc Horta de’n Pau",
        "latitude": 41.92508226,
        "longitude": 2.24934262,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1575",
        "name": "Biblioteca Les Roquetes",
        "address": "Via Favència, 288 B",
        "latitude": 41.44540238,
        "longitude": 2.17712112,
        "openHours": "Juliol i Setembre: dc., dj. i dv. 09:30 - 13:30 i 15:30 - 20:00 | dl. i dt. 15:30 - 20:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1577",
        "name": "Biblioteca",
        "address": "Passeig, 19",
        "latitude": 41.86524067,
        "longitude": 1.97060421,
        "openHours": "dl. a dv. 15:30 - 20:00",
        "hasWater": false
      },
      {
        "id": "1579",
        "name": "La feixa",
        "address": "Ctra. de Manlleu, s/n",
        "latitude": 41.99049201,
        "longitude": 2.30678342,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1580",
        "name": "Casal de gent gran Ca L’Isidret",
        "address": "C. Josep Pla, 174",
        "latitude": 41.41672583,
        "longitude": 2.20681167,
        "openHours": "Juliol: dl. a dv. 09:30 - 13:30 i 16:00 - 20:00 || Agost: Tancat || Setembre: dl. a dv. 09:30 - 13:00 i 16:00 - 19:30",
        "hasWater": false
      },
      {
        "id": "1582",
        "name": "Oficina d'Atenció a la Ciutadania (Ajuntament)",
        "address": "Pl. de la Vila, s/n",
        "latitude": 41.58639733,
        "longitude": 2.23917166,
        "openHours": "10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1583",
        "name": "Piscines del Centre Esportiu Municipal del Carmel",
        "address": "C. Pedrell, 192-202",
        "latitude": 41.42317425,
        "longitude": 2.1585472,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 22:00 | ds. 09:00 - 14:30 | dg. 09:00 - 14:30 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1585",
        "name": "Piscina municipal de Vallparadís",
        "address": "Jdins. de Vallparadís, s/n",
        "latitude": 41.55792152,
        "longitude": 2.02024354,
        "openHours": "10:10 - 14:30 i 15:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1586",
        "name": "Piscina Campoamor",
        "address": "C. de Pardo Bazán, 17, 08204 Sabadell, Barcelona",
        "latitude": 41.52536709,
        "longitude": 2.11198894,
        "openHours": "10:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "1587",
        "name": "Biblioteca Districte 4",
        "address": "C. Infant Martí, 183",
        "latitude": 41.55698761,
        "longitude": 1.99861858,
        "openHours": "dl., dc. i dv. 16:00 - 20:00 | dt. i dj. 09:30 - 13:30 i 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1588",
        "name": "Piscina del Parc de la Creueta del Coll",
        "address": "Pg. Mare de Déu del Coll, 89",
        "latitude": 41.41860939,
        "longitude": 2.14813926,
        "openHours": "Juliol i Agost: dl. a dv. 09:30 - 19:30 | ds. 10:00 - 20:00 | dg. 10:00 - 20:00 || Setembre: Fins el 3: dl. a dv.09:30 - 19:30",
        "hasWater": false
      },
      {
        "id": "1589",
        "name": "Casal gent gran",
        "address": "C. Mare de Déu de Montserrat, 35",
        "latitude": 41.57323783,
        "longitude": 2.48472453,
        "openHours": "09:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1592",
        "name": "MACBA",
        "address": "Pl. dels Àngels, 1",
        "latitude": 41.38305353,
        "longitude": 2.16692192,
        "openHours": "dl. a dv. 10:00 - 19:30 | ds. 10:00 - 19:30 | dg. i festius 10:00 - 14:30",
        "hasWater": true
      },
      {
        "id": "1593",
        "name": "Casal Cívic i Comunitari Terrassa - Sant Pere Nord",
        "address": "Rbla. de Francesc Macià, 257",
        "latitude": 41.5774399,
        "longitude": 2.0243088,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1594",
        "name": "Biblioteca d'Argentona - Joan Fontcuberta i Gel",
        "address": "C. Gran, 3-5",
        "latitude": 41.55450194,
        "longitude": 2.40209,
        "openHours": "dl. a dv. 10: 00 - 13:00 i 16:00 - 20:00 || Vacances del 29/07/2024 al 18/08/2024",
        "hasWater": false
      },
      {
        "id": "1596",
        "name": "Casal de gent gran Pati Llimona",
        "address": "Correu Vell, 5",
        "latitude": 41.38163443,
        "longitude": 2.17970749,
        "openHours": "dl. a dv. 10:00 - 13:00 i 15:00 - 19:30 | ds. 10:00 - 13:00 i 15:00 - 19:30 | dg. 10:00 - 13:00 i 15:00 - 19:30",
        "hasWater": false
      },
      {
        "id": "1597",
        "name": "Sala Annexa de Can Codina",
        "address": "Ctra. de Manresa, 2",
        "latitude": 41.84947959,
        "longitude": 2.22772867,
        "openHours": "Tardes de dl. a dv., del 9 al 12 d'agost",
        "hasWater": false
      },
      {
        "id": "1599",
        "name": "CRAI Biblioteca de Biologia (UB)",
        "address": "Av. Diagonal, 643",
        "latitude": 41.38606281,
        "longitude": 2.12021081,
        "openHours": "Juliol i Setembre: dl. a dv. 08:00 - 20:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1600",
        "name": "Parc Odessa",
        "address": "Av. d'Estrasburg, 112, 08206 Sabadell, Barcelona",
        "latitude": 41.56243998,
        "longitude": 2.07959383,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1605",
        "name": "Casal Cívic i Comunitari Molins de rei - Riera Bonet",
        "address": "C. de Ca la Còrdia, 5",
        "latitude": 41.4042231,
        "longitude": 2.0262042,
        "openHours": "dl. a dv. 09:00 - 13:00 i 15:30 - 22:00",
        "hasWater": true
      },
      {
        "id": "1608",
        "name": "Ateneu municipal",
        "address": "C. Xile, 1-3, 08191 Rubí",
        "latitude": 41.4926869,
        "longitude": 2.033071,
        "openHours": "dj. i ds. 10:00 - 14:00 | dl., dt., dc. i dv. 10:00 - 14:00 i 16:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1610",
        "name": "Piscina de Can Via",
        "address": "C. Rossinyol, s/n",
        "latitude": 41.3656064,
        "longitude": 2.00772158,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1619",
        "name": "Centre cívic Sant Joan",
        "address": "Jardins Francesc Macià, s/n",
        "latitude": 41.22243346,
        "longitude": 1.71847754,
        "openHours": "09:30 - 13:00 i 16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1620",
        "name": "Biblioteca ramon Bosch de Noya",
        "address": "Pl. Homenatge a la vellesa, 10",
        "latitude": 41.42524996,
        "longitude": 1.78573554,
        "openHours": "dl. 15:30 - 20:00 | dt. a dv. 09:30 - 13:30 i 15:30 - 20:00 | ds. 09:30 - 13:30 || Tancat del 29/7 al 18/8",
        "hasWater": true
      },
      {
        "id": "1621",
        "name": "Parc Can Gambús",
        "address": "C. del Kurdistan, s/n, 08205 Sabadell, Barcelona",
        "latitude": 41.54763559,
        "longitude": 2.0808544,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1623",
        "name": "Parc Via Trajana",
        "address": "C. Santander, 58",
        "latitude": 41.4290388,
        "longitude": 2.20372164,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1624",
        "name": "Mercat de Lesseps",
        "address": "C. Verdi, 200-210",
        "latitude": 41.40900766,
        "longitude": 2.15194709,
        "openHours": "Juliol i Setembre: dl., dc. i dj. 08:00 - 15:00 | dt. i dv. 08:00 - 20:00 | ds. 08:00 - 15:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1626",
        "name": "Casal Cívic i Comunitari Sabadell - Casal",
        "address": "C. de Sant Josep, 22",
        "latitude": 41.547914,
        "longitude": 2.1082504,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1628",
        "name": "Can Sanmarti",
        "address": "Pg. Montseny, 60",
        "latitude": 41.72980786,
        "longitude": 2.50499685,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1629",
        "name": "Local Associació propietaris Baronia del Montseny",
        "address": "Av. del Montseny, 0",
        "latitude": 41.66212423,
        "longitude": 2.46579985,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1631",
        "name": "Centre cívic",
        "address": "C. Montseny, 2",
        "latitude": 41.95226696,
        "longitude": 2.32604351,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1632",
        "name": "Centre cívic Poblenou",
        "address": "C. del Remei, 1-9",
        "latitude": 41.56122268,
        "longitude": 2.1301371,
        "openHours": "09:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1633",
        "name": "Centre civic de les Ginesteres",
        "address": "C. Ignasi Barraquer i Barraquer, 14, 8 (Urb. les Ginesteres)",
        "latitude": 41.57357688,
        "longitude": 2.38127979,
        "openHours": "dt. 8:30 - 14:00  || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1634",
        "name": "Casal del poble",
        "address": "Pg. Anselm Clavé, 21, 08262 Callús",
        "latitude": 41.7812482,
        "longitude": 1.78314821,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1635",
        "name": "Parc de Can Sabaté",
        "address": "C. Mineria, 16",
        "latitude": 41.36320426,
        "longitude": 2.13842968,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": false
      },
      {
        "id": "1636",
        "name": "Centre d'iniciatives culturals (cic)",
        "address": "C. del Mossèn Jaume Via, 17",
        "latitude": 41.4398337,
        "longitude": 1.86393882,
        "openHours": "09:00 - 16:00",
        "hasWater": false
      },
      {
        "id": "1637",
        "name": "Parc de la Font de la Via",
        "address": "Parc de la Font de la Via",
        "latitude": 41.48949349,
        "longitude": 2.02730999,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1638",
        "name": "Centre cívic i Espai de gent gran de Baró de Viver",
        "address": "C. Quito, 8",
        "latitude": 41.44842412,
        "longitude": 2.19994299,
        "openHours": "Juliol: dl. a dv. 10:00 - 14:30 i 16:00 - 21:30 || Agost: dl. a dv. 16:00 - 20:00 || Setembre: dl. a dv. 10:00 - 14:30 i 16:00 - 21:30 | ds. 10:00 - 14:00 i 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1639",
        "name": "Fàbrica de Cultura- Tèxtil Rase",
        "address": "C. Llinars, 61",
        "latitude": 41.63801664,
        "longitude": 2.36258306,
        "openHours": "dl. a dj. 09:30 - 22:00 | dv. 09:30 - 21:00 || Tancat del 19 d’agost al 8 de setembre",
        "hasWater": true
      },
      {
        "id": "1640",
        "name": "Sala polivalent",
        "address": "Pg. Pla de Teia, s/n",
        "latitude": 42.12633849,
        "longitude": 2.25699433,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1641",
        "name": "Piscines del Centre Esportiu Municipal Sant Andreu - La Sagrera",
        "address": "C. Sta. Coloma, 25",
        "latitude": 41.42976663,
        "longitude": 2.19273391,
        "openHours": "Juliol i Agost: dl. a dv. 06:30 - 21:30 | ds. 06:30 - 20:00 | dg. 08:00 - 13:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1644",
        "name": "Parc de les Planes",
        "address": "C. Teide, 88",
        "latitude": 41.36808675,
        "longitude": 2.10508259,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1646",
        "name": "Jardins de Laribal",
        "address": "Pg. Santa Madrona, 2",
        "latitude": 41.36853111,
        "longitude": 2.1569403,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": false
      },
      {
        "id": "1647",
        "name": "Ajuntament Sant Andreu De La Barca",
        "address": "Pl. Ajuntament, 1",
        "latitude": 41.45030892,
        "longitude": 1.97116997,
        "openHours": "09:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1649",
        "name": "CEM Olímpics Vall d'Hebron",
        "address": "Pg. Vall Hebron, 166-176",
        "latitude": 41.42816686,
        "longitude": 2.14496451,
        "openHours": "dl. a dv. 07:00 - 22:30 | ds. 09:00 - 20:00 | dg. 09:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "1650",
        "name": "Poliesportiu muncipal Salvador Gimeno",
        "address": "C. Major, 75",
        "latitude": 41.36866813,
        "longitude": 2.05235308,
        "openHours": "Juny, juliol i setembre: dl. a dv. 06:30 - 22:30 | ds. 08:00 - 21:00 | dg. 09:00 - 14:30 || Agost: fins 15/08 dl. a ds. 12:00 - 18:00 | fins 31/08 dl. a dv. 06:30 - 22:30 | ds. 08:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "1651",
        "name": "Renfe - Mn. Gudiol",
        "address": "Renfe - Mn Gudiol",
        "latitude": 41.92960608,
        "longitude": 2.24878377,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1652",
        "name": "Poliesportiu Can Casablanques",
        "address": "C. Priorat, s/n",
        "latitude": 41.5359766,
        "longitude": 2.08263731,
        "openHours": "09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1654",
        "name": "Biblioteca La Ginesta",
        "address": "Pl. de l'U d'Octubre de 2017, 1, 08859 Begues",
        "latitude": 41.33073591,
        "longitude": 1.918417,
        "openHours": "Fins 02/08: dl. a dv. 15:00 - 20:30",
        "hasWater": false
      },
      {
        "id": "1656",
        "name": "Parc d'Europa",
        "address": "Pg. de Can Taió, 75, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.52149702,
        "longitude": 2.18204831,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1657",
        "name": "Associació de veïns Valldaura",
        "address": "C. Ausiàs March, 10",
        "latitude": 41.7243339,
        "longitude": 1.81756932,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1658",
        "name": "Centre cívic Carmel",
        "address": "C. Santuari, 27",
        "latitude": 41.42029139,
        "longitude": 2.15120389,
        "openHours": "Juliol i Setembre: dl. a dv. 09:00 - 21:15 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1659",
        "name": "Parc de l’Avinguda dels Països Catalans amb el carrer del Remei",
        "address": "Parc de l’Av. dels Països Catalans amb el C. del Remei",
        "latitude": 41.92103259,
        "longitude": 2.24914247,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1660",
        "name": "Parc de les Tretze Roses",
        "address": "C. d'Ascó, 22",
        "latitude": 41.3515491,
        "longitude": 2.14025935,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1661",
        "name": "Centre cívic Maria Aurélia Capmany",
        "address": "Av. ďÀngel Sallent, 55",
        "latitude": 41.55738652,
        "longitude": 1.99973642,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 14:00  || Agost tancat",
        "hasWater": true
      },
      {
        "id": "1663",
        "name": "Centre cívic Can Balsach",
        "address": "Ctra. de Prats de Lluçanès, 2, 08208 Sabadell, Barcelona",
        "latitude": 41.55581467,
        "longitude": 2.1025735,
        "openHours": "09:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1664",
        "name": "Mercat municipal de Manlleu",
        "address": "C. Pintor Guàrdia, 6",
        "latitude": 42.00496648,
        "longitude": 2.285371,
        "openHours": "dl. a ds. 08:00 - 14:00 | dj. i dv. 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1666",
        "name": "Plaça de la Germandat",
        "address": "Pl. de la Germandat",
        "latitude": 41.60090734,
        "longitude": 2.44675635,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1669",
        "name": "Biblioteca Jaume Fuster",
        "address": "Pl. de Lesseps, 20-22",
        "latitude": 41.40749115,
        "longitude": 2.14977569,
        "openHours": "dl. 09:30 - 13:30 i 15:30 - 20:30 | dt., dc., dj. i dv. 09:30 - 20:30 | Sala d'estudi: dl. a dj. 20:30 - 00:00 | ds. 10:00 - 14:00 i 16:00 - 20:00 | dg. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1672",
        "name": "Local de la gent gran",
        "address": "C. Balmes, 30",
        "latitude": 41.86848462,
        "longitude": 2.11126359,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1674",
        "name": "Mercat municipal",
        "address": "C. Cal Gerrer, 1, 08191 Rubí",
        "latitude": 41.48938708,
        "longitude": 2.03501157,
        "openHours": "dl. 08:00 - 13:00 | dt. a dj. 07:30 - 13:30 | dv. 07:00 - 20:00 | ds. 07:00 - 14:30",
        "hasWater": false
      },
      {
        "id": "1675",
        "name": "Casal de gent gran Navas",
        "address": "C. Capella, 16",
        "latitude": 41.41685959,
        "longitude": 2.18154154,
        "openHours": "Juliol: dl. a dv. 10:00 - 13:00 i 16:00 - 20:00 | ds. 10:00 - 13:00 i 16:00 - 19:30 | dg. 10:00 - 13:00 i 16:00 - 19:30 || Agost: dl. a dv. 16:00 - 20:00 || Setembre: dl. a dv. 09:30 - 13:00 i 16:00 - 19:30 | ds. 10:00 - 13:00 i 16:00 - 19:30 | dg. 10:00 - 13:00 i 16:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "1677",
        "name": "Parc del Clot",
        "address": "Escultors Claperós, 55-63",
        "latitude": 41.40877131,
        "longitude": 2.19051455,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1678",
        "name": "Casal gent gran Asoveen",
        "address": "C. Bruc, 35, 08150 Parets del Vallès",
        "latitude": 41.55709215,
        "longitude": 2.2211032,
        "openHours": "15:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1680",
        "name": "Casal de barri Can Carol",
        "address": "Cambrils, 26",
        "latitude": 41.41239318,
        "longitude": 2.14595673,
        "openHours": "Juliol i Setembre: dl. 16:00 - 21:00 | dt. a dv. 10:00 - 13:00 i 16:00 - 21:00 | ds. 11:00 - 14:00 i 16:00 - 21:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1681",
        "name": "Escola Bressol Municipal La Mar",
        "address": "C. d'Andrea Dòria, 40",
        "latitude": 41.38075353,
        "longitude": 2.19279429,
        "openHours": "Juliol: Tancat | ds. 17:30 - 20:00 || Agost: Tancat || Setembre: Tancat | Fins el 14: ds. 17:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "1682",
        "name": "Espai Jove Palau Alòs",
        "address": "Sant Pere Més Baix, 55",
        "latitude": 41.38818451,
        "longitude": 2.17853304,
        "openHours": "Juliol i Setembre: dl. a dv. 10:00 - 14:00 i 15:00 - 22:00 | ds. 10:00 - 13:00 i 17:00 - 22:00 | dg. 17:00 - 22:00 || Agost: Tancat",
        "hasWater": false
      },
      {
        "id": "1683",
        "name": "Torre d'en Gorgs",
        "address": "C. Torre d'en Gorgs, 40",
        "latitude": 41.51156414,
        "longitude": 2.11999969,
        "openHours": "dl. a dv. 08:00 - 15:00 || Tancat tres primeres setmanes Agost",
        "hasWater": true
      },
      {
        "id": "1684",
        "name": "Casal de gent gran Barceloneta (CC Barceloneta)",
        "address": "C. Conreria, 1-9",
        "latitude": 41.38029953,
        "longitude": 2.19231615,
        "openHours": "dl. a dv. 09:00 - 22:00 | ds. 10:00 - 15:00 i 16:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "1685",
        "name": "Piscina municipal estiu",
        "address": "C. Sant Jordi, s/n",
        "latitude": 41.87022929,
        "longitude": 2.2796028,
        "openHours": "dl. a dv. 10:00 - 20:00 | ds., dg. i festius de 10:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1688",
        "name": "Piscines del Centre Esportiu Municipal Artesania",
        "address": "C. Artesania, 63",
        "latitude": 41.44415661,
        "longitude": 2.17107096,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 22:00 | ds. 09:00 - 13:30 | dg. 09:00 - 13:30 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1690",
        "name": "Espai jove Can Muscons",
        "address": "Camí del cementiri, 15, 08788 Vilanova del Camí",
        "latitude": 41.56899781,
        "longitude": 1.6341234,
        "openHours": "dl. a dv. 08:00 - 14:00 i 16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1691",
        "name": "Piscina del Centre Esportiu Municipal Sardenya",
        "address": "C. Sardenya, 549-553",
        "latitude": 41.41209386,
        "longitude": 2.16222576,
        "openHours": "Juliol i Agost: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:30 | dg. 08:30 - 15:30 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1692",
        "name": "Biblioteca Antoni Comas",
        "address": "C. d'Enric Pla de la Riba, 110",
        "latitude": 41.54481449,
        "longitude": 2.45323949,
        "openHours": "10:00 - 13:00 i 16:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1693",
        "name": "Local Social de Ca l'Artigues",
        "address": "C. Ribera d'Ebre, 81, 08186 LLiçà d'Amunt",
        "latitude": 41.61741224,
        "longitude": 2.21676117,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1694",
        "name": "Centre cívic El Roure",
        "address": "Av. Sitges, 14, 08859 Begues",
        "latitude": 41.33091223,
        "longitude": 1.91831871,
        "openHours": "Fins 02/08: dl. a dv. 09:30 - 21:30",
        "hasWater": false
      },
      {
        "id": "1696",
        "name": "Centre Esportiu Sagnier",
        "address": "C. Frederica Montseny, 2-8",
        "latitude": 41.32186189,
        "longitude": 2.08302554,
        "openHours": "dl. a dv. 07:15 - 22:30 | ds. 08:00- 20:00 | dg. 08:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1697",
        "name": "Parc del Putxet",
        "address": "C. de Manacor, 9",
        "latitude": 41.40825165,
        "longitude": 2.14246218,
        "openHours": "dl. a dv. 10:00 - 22:30 | ds. 10:00 - 22:30 | dg. 10:00 - 22:30",
        "hasWater": true
      },
      {
        "id": "1698",
        "name": "Parc del sot d'en Barriques",
        "address": "Av. Catalunya, 117, 08150 Parets del Vallès",
        "latitude": 41.56567084,
        "longitude": 2.22871293,
        "openHours": "00:00 - 24:00",
        "hasWater": true
      },
      {
        "id": "1701",
        "name": "Casal Cívic i Comunitari Sallent - Casal",
        "address": "C. de Santa Cristina, 2",
        "latitude": 41.8247121,
        "longitude": 1.8917479,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1702",
        "name": "Biblioteca municipal de Tordera",
        "address": "C. de Maragall, 6",
        "latitude": 41.69682217,
        "longitude": 2.72173744,
        "openHours": "10:00 - 13:00 i 16:00 i 20:00",
        "hasWater": true
      },
      {
        "id": "1703",
        "name": "Centre cultural Mercè Rodoreda",
        "address": "C. Major, 69",
        "latitude": 41.36716827,
        "longitude": 2.05407531,
        "openHours": "Juny: dl. i dj. 15:30 - 20:30 | dt., dc. i dv. 10:00 - 14:00 i 16:30 - 20:30 | ds. 10:00 - 14:00 || Juliol i agost: dl. i dj. 15:30 - 20:30 | dt. i dc. 10:00 - 14:00 i 15:30 - 20:30 | dv. 10:00 - 14:00 || Tancat de l’1 al 18 d’agost || Setembre: dl. i dj. 15:30 - 20:30 | Dt., dc. i dv. 10:00 - 14:00 i 15:30 - 20:30 | ds. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1704",
        "name": "Centre cívic La Collada Sis Camins",
        "address": "C. Turbina, 19",
        "latitude": 41.22604684,
        "longitude": 1.69586887,
        "openHours": "09:30 - 13:00 i 14:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1706",
        "name": "Biblioteca municipal Les Voltes",
        "address": "C. Nou, 7, 08620 Sant Vicenç dels Horts",
        "latitude": 41.39328723,
        "longitude": 2.01142598,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1709",
        "name": "Masia Molí de Can Batlle",
        "address": "C. Molí, 2, 08759 Vallirana, Barcelona",
        "latitude": 41.38410941,
        "longitude": 1.93265865,
        "openHours": "dl. a dv. 08:30 - 14:30 i 16:00 - 21:00 || ds. 10:00 - 13:00 || Agost: 08:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1712",
        "name": "Junta Local Creu Roja",
        "address": "Pl. del Campus, 1",
        "latitude": 41.56548528,
        "longitude": 2.00569677,
        "openHours": "08:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "1715",
        "name": "Casal Cívic i Comunitari Badalona - Juan Valera",
        "address": "C. de Juan Valera, 55 baixos",
        "latitude": 41.4399152,
        "longitude": 2.2222053,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1717",
        "name": "Museu del  Cantir",
        "address": "Pl. Esglesia, 9",
        "latitude": 41.55419955,
        "longitude": 2.40039937,
        "openHours": "10:00 - 14:00 i 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1718",
        "name": "La Ludo",
        "address": "Pas Institut Escola, 1",
        "latitude": 41.38727144,
        "longitude": 2.18711035,
        "openHours": "Juliol i Setembre: dl. a dj. 10:00 - 13:30 i 16:30 - 18:30 | ds. 10:00 - 13:30 | dg. 10:00 - 13:30 || Agost: dl. a dj. 10:00 - 13:30 | ds. 10:00 - 13:30 | dg. 10:00 - 13:30",
        "hasWater": true
      },
      {
        "id": "1720",
        "name": "Associació de veïns de Cal Gravat",
        "address": "Pl. Cal Gravat, 2 i 5 baixos",
        "latitude": 41.7199929,
        "longitude": 1.84393072,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1721",
        "name": "Passeig Anselm Clavé",
        "address": "Pg. Anselm Clavé",
        "latitude": 41.7812683,
        "longitude": 1.78353069,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1723",
        "name": "Casal Cívic i Comunitari Sant Boi de Llobregat - la Muntanyeta",
        "address": "C. d'Eusebi Güell, 73 baixos",
        "latitude": 41.3472199,
        "longitude": 1.9953374,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1724",
        "name": "Piscines del Centre Esportiu Municipal Júpiter",
        "address": "C. Agricultura, 232",
        "latitude": 41.41771714,
        "longitude": 2.20199617,
        "openHours": "Juliol: dl. a dv. 07:00 - 23:00 | ds. 09:00 - 20:00 | dg. 09:00 - 15:00 || Agost: dl. a dv. 07:00 - 23:00 | ds. 08:00 - 21:00 | dg. 09:00 - 15:00 || Setembre: Indefinit",
        "hasWater": false
      },
      {
        "id": "1725",
        "name": "Casal cívic Vapor Gran",
        "address": "Pg. del Vapor Gran, 39",
        "latitude": 41.56003859,
        "longitude": 2.013629,
        "openHours": "dl. a dv. 09:00 - 14:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "1726",
        "name": "Biblioteca Oriol Bohigas de l'Escola Tècnica Superior d'Arquitectura de Barcelona (UPC)",
        "address": "Av. Diagonal, 649",
        "latitude": 41.38500773,
        "longitude": 2.11597404,
        "openHours": "Juliol: dl. a dv. 08:30 - 14:00 || Agost: Tancat || Setembre: Del 1-10: dl. a dv. 08:20 - 14:00 | Després: dl. a dv. 08:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "1727",
        "name": "Piscina blava municipal",
        "address": "C. Rec del Corronaire, 8",
        "latitude": 41.5289232,
        "longitude": 1.68422578,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1729",
        "name": "Plaça Focs de Sant Joan",
        "address": "Pl. Focs de Sant Joan",
        "latitude": 41.33405402,
        "longitude": 2.04069933,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1732",
        "name": "Museu Olímpic i de l'Esport Joan Antoni Samaranch",
        "address": "Av. de l'Estadi, 60",
        "latitude": 41.36650537,
        "longitude": 2.15751569,
        "openHours": "dt. a dv. 10:00 - 19:00 | ds. 10:00 - 19:00 | dg. 10:00 - 14:30",
        "hasWater": false
      },
      {
        "id": "1733",
        "name": "Pista coberta \"alcalde Josep Soler\"",
        "address": "Av. Diputació, 11",
        "latitude": 41.36090004,
        "longitude": 1.6692437,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1735",
        "name": "Parc de Les Fonts",
        "address": "Parc de Les Fonts",
        "latitude": 41.52072307,
        "longitude": 2.03538374,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1738",
        "name": "Centre cívic Sabadell Centre",
        "address": "C. de Sant Josep, 22, 08202 Sabadell, Barcelona",
        "latitude": 41.54857207,
        "longitude": 2.1105986,
        "openHours": "09:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "1739",
        "name": "Mercat de Tres Torres",
        "address": "C. Els Vergós, 2",
        "latitude": 41.39991668,
        "longitude": 2.13125782,
        "openHours": "Juliol i Setembre: dl. a dv. 08:00 - 14:00 | ds. 08:00 - 14:00 || Agost: Tancat",
        "hasWater": true
      },
      {
        "id": "1743",
        "name": "Piscina municipal",
        "address": "Pg. de Carme Vidal, 4",
        "latitude": 41.87770896,
        "longitude": 2.03377588,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1744",
        "name": "Parròquia de Santa Agnés",
        "address": "C. Sant Elies, 23",
        "latitude": 41.40102088,
        "longitude": 2.14445973,
        "openHours": "dl. a dv. 08:30 - 21:00 | ds. 08:30 - 21:00 | dg. 08:30 - 21:00",
        "hasWater": false
      },
      {
        "id": "1745",
        "name": "Edifici De La República",
        "address": "C. Arcadi Balaguer",
        "latitude": 41.28021442,
        "longitude": 1.97634192,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1750",
        "name": "Piscines municipals",
        "address": "Pg. de la Generalitat, s/n",
        "latitude": 41.98780614,
        "longitude": 2.31063708,
        "openHours": "10:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1751",
        "name": "Can Mas de la Riera",
        "address": "Can Mas de la Riera",
        "latitude": 41.42027318,
        "longitude": 1.78762851,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1753",
        "name": "Zona esportiva",
        "address": "Ctra/ BV-3008 a Calaf, km. 0.3",
        "latitude": 41.75121108,
        "longitude": 1.80323922,
        "openHours": "10:30 - 20:30",
        "hasWater": false
      },
      {
        "id": "1754",
        "name": "CEM Can Cuyàs",
        "address": "Av. Rasos de Peguera",
        "latitude": 41.45991983,
        "longitude": 2.16813325,
        "openHours": "dl. a dv. 08:00 - 22:00 | ds. 09:00 - 14:00 | dg. 09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1758",
        "name": "Arborètum del Castell",
        "address": "C. del Castell, 35",
        "latitude": 41.49491458,
        "longitude": 2.02682931,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1759",
        "name": "Biblioteca de Pomar",
        "address": "Av. Primer de Maig, s/n",
        "latitude": 41.46489565,
        "longitude": 2.25050154,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1763",
        "name": "Centre cívic Joan Maragall",
        "address": "C. Major, 17",
        "latitude": 41.38176403,
        "longitude": 2.08034181,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1764",
        "name": "Centre cívic Barri la Pau",
        "address": "C. de la Verge del Cap, 26, 08788 Vilanova del Camí, Barcelona",
        "latitude": 41.5733499,
        "longitude": 1.64473704,
        "openHours": "14:15 - 19:15",
        "hasWater": true
      },
      {
        "id": "1765",
        "name": "Escola Ramon Llull",
        "address": "Av. Diagonal, 275",
        "latitude": 41.40087879,
        "longitude": 2.17778952,
        "openHours": "Juliol i Agost: dl. a dv. 17:30 - 20:30 | ds. 17:30 - 20:30 | dg. 17:30 - 20:30 || Setembre: Tancat",
        "hasWater": true
      },
      {
        "id": "1766",
        "name": "Sala salut Pastor (Patronal)",
        "address": "C. Barcelona, 65",
        "latitude": 41.53307182,
        "longitude": 2.08263549,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1767",
        "name": "Creu Roja Masnou",
        "address": "Pg. de la Riera, s/n",
        "latitude": 41.48347287,
        "longitude": 2.33687596,
        "openHours": "09:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1769",
        "name": "Serveis Socials",
        "address": "C. Salvador Espriu, 72, 08130 Santa Perpètua de Mogoda",
        "latitude": 41.53154195,
        "longitude": 2.17762569,
        "openHours": "dl. a dv. 08:00 - 15:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "1771",
        "name": "Biblioteca Gabriel García Márquez",
        "address": "Pl. De Carmen Balcells Segalà, 1",
        "latitude": 41.41716569,
        "longitude": 2.20008979,
        "openHours": "Juliol i Agost: dl., dc. i dv. 09:30 - 13:30 i 15:30 - 20:30 | dt. i dj. 09:30 - 20:30 | del 29 juliol al 18 d'agost | ds. 10:00 - 14:00 || Setembre: dl. i dc. 09:30 - 13:30 i 15:30 - 20:30 | dt., dj. i dv. 09:30 - 20:30 | ds. 10:00 - 14:00 i 16:00 - 20:00 | dg. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1772",
        "name": "CEM Trinitat Vella",
        "address": "Via Bàrcino, 84",
        "latitude": 41.45146247,
        "longitude": 2.19312813,
        "openHours": "dl. a dv. 07:00 - 23:00 | ds. 08:00 - 20:00 | dg. 08:00 - 14:30",
        "hasWater": true
      },
      {
        "id": "1773",
        "name": "Casal Cívic i Comunitari Barcelona - Sants",
        "address": "C. de Violant d'Hongria, 135 baixos",
        "latitude": 41.3800208,
        "longitude": 2.1309057,
        "openHours": "dl. a dv. 09:00 - 14:00 i 15:00 - 21:00 | dg. 10:00 - 13:30 i 15:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "1775",
        "name": "Casal de gent gran Ca n'Arús",
        "address": "Av. del Carrilet, 312, 08901 L'Hospitalet de Llobregat",
        "latitude": 41.3582098,
        "longitude": 2.10221315,
        "openHours": "10:00 - 13:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1776",
        "name": "Casal Cívic i Comunitari l'Hospitalet de Llobregat  - Casal",
        "address": "C. de Josep Prats, 62-64",
        "latitude": 41.3579701,
        "longitude": 2.0784076,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1777",
        "name": "Biblioteca Guillem de Berguedà",
        "address": "Av. 1 d'octubre, 5-7",
        "latitude": 41.97418615,
        "longitude": 1.87416695,
        "openHours": "dl. a dv. 15:30 - 20:00 | dt. i dj. 09:30 - 13:30 i 15:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1779",
        "name": "Casal de la gent gran i tendals en espais públics exteriors",
        "address": "Pl. de la Vila, 1",
        "latitude": 41.40446031,
        "longitude": 1.70109485,
        "openHours": "09:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "1780",
        "name": "Associació de veïns Mion-Puigberenguer",
        "address": "C. Florida, 24, 08242 Manresa",
        "latitude": 41.7374814,
        "longitude": 1.82132022,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1785",
        "name": "Escola Rius i Taulet",
        "address": "Pl. Lesseps, 19",
        "latitude": 41.40790065,
        "longitude": 2.15033985,
        "openHours": "Juliol i Agost: dl. a dv. 17:30 - 20:30 | ds. 17:30 - 20:30 | dg. 17:30 - 20:30 || Setembre: Tancat",
        "hasWater": true
      }
    ]
  },
  {
    "code": "17",
    "names": {
      "en": "Girona",
      "es": "Gerona",
      "ca": "Girona"
    },
    "cities": [
      {
        "code": "001",
        "names": {
          "en": "Agullana",
          "es": "Agullana",
          "ca": "Agullana"
        }
      },
      {
        "code": "002",
        "names": {
          "en": "Aiguaviva",
          "es": "Aiguaviva",
          "ca": "Aiguaviva"
        }
      },
      {
        "code": "003",
        "names": {
          "en": "Albanyà",
          "es": "Albanyà",
          "ca": "Albanyà"
        }
      },
      {
        "code": "004",
        "names": {
          "en": "Albons",
          "es": "Albons",
          "ca": "Albons"
        }
      },
      {
        "code": "006",
        "names": {
          "en": "Alp",
          "es": "Alp",
          "ca": "Alp"
        }
      },
      {
        "code": "007",
        "names": {
          "en": "Amer",
          "es": "Amer",
          "ca": "Amer"
        }
      },
      {
        "code": "008",
        "names": {
          "en": "Anglès",
          "es": "Anglès",
          "ca": "Anglès"
        }
      },
      {
        "code": "009",
        "names": {
          "en": "Arbúcies",
          "es": "Arbúcies",
          "ca": "Arbúcies"
        }
      },
      {
        "code": "010",
        "names": {
          "en": "Argelaguer",
          "es": "Argelaguer",
          "ca": "Argelaguer"
        }
      },
      {
        "code": "011",
        "names": {
          "en": "Armentera, L'",
          "es": "Armentera, L'",
          "ca": "Armentera, L'"
        }
      },
      {
        "code": "012",
        "names": {
          "en": "Avinyonet de Puigventós",
          "es": "Avinyonet de Puigventós",
          "ca": "Avinyonet de Puigventós"
        }
      },
      {
        "code": "015",
        "names": {
          "en": "Banyoles",
          "es": "Banyoles",
          "ca": "Banyoles"
        }
      },
      {
        "code": "016",
        "names": {
          "en": "Bàscara",
          "es": "Bàscara",
          "ca": "Bàscara"
        }
      },
      {
        "code": "013",
        "names": {
          "en": "Begur",
          "es": "Begur",
          "ca": "Begur"
        }
      },
      {
        "code": "018",
        "names": {
          "en": "Bellcaire d'Empordà",
          "es": "Bellcaire d'Empordà",
          "ca": "Bellcaire d'Empordà"
        }
      },
      {
        "code": "019",
        "names": {
          "en": "Besalú",
          "es": "Besalú",
          "ca": "Besalú"
        }
      },
      {
        "code": "020",
        "names": {
          "en": "Bescanó",
          "es": "Bescanó",
          "ca": "Bescanó"
        }
      },
      {
        "code": "021",
        "names": {
          "en": "Beuda",
          "es": "Beuda",
          "ca": "Beuda"
        }
      },
      {
        "code": "022",
        "names": {
          "en": "Bisbal d'Empordà, La",
          "es": "Bisbal d'Empordà, La",
          "ca": "Bisbal d'Empordà, La"
        }
      },
      {
        "code": "234",
        "names": {
          "en": "Biure",
          "es": "Biure",
          "ca": "Biure"
        }
      },
      {
        "code": "023",
        "names": {
          "en": "Blanes",
          "es": "Blanes",
          "ca": "Blanes"
        }
      },
      {
        "code": "029",
        "names": {
          "en": "Boadella i les Escaules",
          "es": "Boadella i les Escaules",
          "ca": "Boadella i les Escaules"
        }
      },
      {
        "code": "024",
        "names": {
          "en": "Bolvir",
          "es": "Bolvir",
          "ca": "Bolvir"
        }
      },
      {
        "code": "025",
        "names": {
          "en": "Bordils",
          "es": "Bordils",
          "ca": "Bordils"
        }
      },
      {
        "code": "026",
        "names": {
          "en": "Borrassà",
          "es": "Borrassà",
          "ca": "Borrassà"
        }
      },
      {
        "code": "027",
        "names": {
          "en": "Breda",
          "es": "Breda",
          "ca": "Breda"
        }
      },
      {
        "code": "028",
        "names": {
          "en": "Brunyola i Sant Martí Sapresa",
          "es": "Brunyola i Sant Martí Sapresa",
          "ca": "Brunyola i Sant Martí Sapresa"
        }
      },
      {
        "code": "031",
        "names": {
          "en": "Cabanelles",
          "es": "Cabanelles",
          "ca": "Cabanelles"
        }
      },
      {
        "code": "030",
        "names": {
          "en": "Cabanes",
          "es": "Cabanes",
          "ca": "Cabanes"
        }
      },
      {
        "code": "032",
        "names": {
          "en": "Cadaqués",
          "es": "Cadaqués",
          "ca": "Cadaqués"
        }
      },
      {
        "code": "033",
        "names": {
          "en": "Caldes de Malavella",
          "es": "Caldes de Malavella",
          "ca": "Caldes de Malavella"
        }
      },
      {
        "code": "034",
        "names": {
          "en": "Calonge i Sant Antoni",
          "es": "Calonge i Sant Antoni",
          "ca": "Calonge i Sant Antoni"
        }
      },
      {
        "code": "035",
        "names": {
          "en": "Camós",
          "es": "Camós",
          "ca": "Camós"
        }
      },
      {
        "code": "036",
        "names": {
          "en": "Campdevànol",
          "es": "Campdevànol",
          "ca": "Campdevànol"
        }
      },
      {
        "code": "037",
        "names": {
          "en": "Campelles",
          "es": "Campelles",
          "ca": "Campelles"
        }
      },
      {
        "code": "038",
        "names": {
          "en": "Campllong",
          "es": "Campllong",
          "ca": "Campllong"
        }
      },
      {
        "code": "039",
        "names": {
          "en": "Camprodon",
          "es": "Camprodon",
          "ca": "Camprodon"
        }
      },
      {
        "code": "040",
        "names": {
          "en": "Canet d'Adri",
          "es": "Canet d'Adri",
          "ca": "Canet d'Adri"
        }
      },
      {
        "code": "041",
        "names": {
          "en": "Cantallops",
          "es": "Cantallops",
          "ca": "Cantallops"
        }
      },
      {
        "code": "042",
        "names": {
          "en": "Capmany",
          "es": "Capmany",
          "ca": "Capmany"
        }
      },
      {
        "code": "044",
        "names": {
          "en": "Cassà de la Selva",
          "es": "Cassà de la Selva",
          "ca": "Cassà de la Selva"
        }
      },
      {
        "code": "048",
        "names": {
          "en": "Castell d'Aro, Platja d'Aro i s'Agaró",
          "es": "Castell d'Aro, Platja d'Aro i s'Agaró",
          "ca": "Castell d'Aro, Platja d'Aro i s'Agaró"
        }
      },
      {
        "code": "046",
        "names": {
          "en": "Castellfollit de la Roca",
          "es": "Castellfollit de la Roca",
          "ca": "Castellfollit de la Roca"
        }
      },
      {
        "code": "047",
        "names": {
          "en": "Castelló d'Empúries",
          "es": "Castelló d'Empúries",
          "ca": "Castelló d'Empúries"
        }
      },
      {
        "code": "189",
        "names": {
          "en": "Cellera de Ter, La",
          "es": "Cellera de Ter, La",
          "ca": "Cellera de Ter, La"
        }
      },
      {
        "code": "049",
        "names": {
          "en": "Celrà",
          "es": "Celrà",
          "ca": "Celrà"
        }
      },
      {
        "code": "050",
        "names": {
          "en": "Cervià de Ter",
          "es": "Cervià de Ter",
          "ca": "Cervià de Ter"
        }
      },
      {
        "code": "051",
        "names": {
          "en": "Cistella",
          "es": "Cistella",
          "ca": "Cistella"
        }
      },
      {
        "code": "054",
        "names": {
          "en": "Colera",
          "es": "Colera",
          "ca": "Colera"
        }
      },
      {
        "code": "055",
        "names": {
          "en": "Colomers",
          "es": "Colomers",
          "ca": "Colomers"
        }
      },
      {
        "code": "057",
        "names": {
          "en": "Corçà",
          "es": "Corçà",
          "ca": "Corçà"
        }
      },
      {
        "code": "056",
        "names": {
          "en": "Cornellà del Terri",
          "es": "Cornellà del Terri",
          "ca": "Cornellà del Terri"
        }
      },
      {
        "code": "058",
        "names": {
          "en": "Crespià",
          "es": "Crespià",
          "ca": "Crespià"
        }
      },
      {
        "code": "901",
        "names": {
          "en": "Cruïlles, Monells i Sant Sadurní de l'Heura",
          "es": "Cruïlles, Monells i Sant Sadurní de l'Heura",
          "ca": "Cruïlles, Monells i Sant Sadurní de l'Heura"
        }
      },
      {
        "code": "060",
        "names": {
          "en": "Darnius",
          "es": "Darnius",
          "ca": "Darnius"
        }
      },
      {
        "code": "061",
        "names": {
          "en": "Das",
          "es": "Das",
          "ca": "Das"
        }
      },
      {
        "code": "062",
        "names": {
          "en": "Escala, L'",
          "es": "Escala, L'",
          "ca": "Escala, L'"
        }
      },
      {
        "code": "063",
        "names": {
          "en": "Espinelves",
          "es": "Espinelves",
          "ca": "Espinelves"
        }
      },
      {
        "code": "064",
        "names": {
          "en": "Espolla",
          "es": "Espolla",
          "ca": "Espolla"
        }
      },
      {
        "code": "065",
        "names": {
          "en": "Esponellà",
          "es": "Esponellà",
          "ca": "Esponellà"
        }
      },
      {
        "code": "005",
        "names": {
          "en": "Far d'Empordà, El",
          "es": "Far d'Empordà, El",
          "ca": "Far d'Empordà, El"
        }
      },
      {
        "code": "066",
        "names": {
          "en": "Figueres",
          "es": "Figueres",
          "ca": "Figueres"
        }
      },
      {
        "code": "067",
        "names": {
          "en": "Flaçà",
          "es": "Flaçà",
          "ca": "Flaçà"
        }
      },
      {
        "code": "068",
        "names": {
          "en": "Foixà",
          "es": "Foixà",
          "ca": "Foixà"
        }
      },
      {
        "code": "069",
        "names": {
          "en": "Fontanals de Cerdanya",
          "es": "Fontanals de Cerdanya",
          "ca": "Fontanals de Cerdanya"
        }
      },
      {
        "code": "070",
        "names": {
          "en": "Fontanilles",
          "es": "Fontanilles",
          "ca": "Fontanilles"
        }
      },
      {
        "code": "071",
        "names": {
          "en": "Fontcoberta",
          "es": "Fontcoberta",
          "ca": "Fontcoberta"
        }
      },
      {
        "code": "902",
        "names": {
          "en": "Forallac",
          "es": "Forallac",
          "ca": "Forallac"
        }
      },
      {
        "code": "073",
        "names": {
          "en": "Fornells de la Selva",
          "es": "Fornells de la Selva",
          "ca": "Fornells de la Selva"
        }
      },
      {
        "code": "074",
        "names": {
          "en": "Fortià",
          "es": "Fortià",
          "ca": "Fortià"
        }
      },
      {
        "code": "075",
        "names": {
          "en": "Garrigàs",
          "es": "Garrigàs",
          "ca": "Garrigàs"
        }
      },
      {
        "code": "076",
        "names": {
          "en": "Garrigoles",
          "es": "Garrigoles",
          "ca": "Garrigoles"
        }
      },
      {
        "code": "077",
        "names": {
          "en": "Garriguella",
          "es": "Garriguella",
          "ca": "Garriguella"
        }
      },
      {
        "code": "078",
        "names": {
          "en": "Ger",
          "es": "Ger",
          "ca": "Ger"
        }
      },
      {
        "code": "079",
        "names": {
          "en": "Girona",
          "es": "Girona",
          "ca": "Girona"
        }
      },
      {
        "code": "080",
        "names": {
          "en": "Gombrèn",
          "es": "Gombrèn",
          "ca": "Gombrèn"
        }
      },
      {
        "code": "081",
        "names": {
          "en": "Gualta",
          "es": "Gualta",
          "ca": "Gualta"
        }
      },
      {
        "code": "082",
        "names": {
          "en": "Guils de Cerdanya",
          "es": "Guils de Cerdanya",
          "ca": "Guils de Cerdanya"
        }
      },
      {
        "code": "083",
        "names": {
          "en": "Hostalric",
          "es": "Hostalric",
          "ca": "Hostalric"
        }
      },
      {
        "code": "084",
        "names": {
          "en": "Isòvol",
          "es": "Isòvol",
          "ca": "Isòvol"
        }
      },
      {
        "code": "085",
        "names": {
          "en": "Jafre",
          "es": "Jafre",
          "ca": "Jafre"
        }
      },
      {
        "code": "086",
        "names": {
          "en": "Jonquera, La",
          "es": "Jonquera, La",
          "ca": "Jonquera, La"
        }
      },
      {
        "code": "087",
        "names": {
          "en": "Juià",
          "es": "Juià",
          "ca": "Juià"
        }
      },
      {
        "code": "088",
        "names": {
          "en": "Lladó",
          "es": "Lladó",
          "ca": "Lladó"
        }
      },
      {
        "code": "089",
        "names": {
          "en": "Llagostera",
          "es": "Llagostera",
          "ca": "Llagostera"
        }
      },
      {
        "code": "090",
        "names": {
          "en": "Llambilles",
          "es": "Llambilles",
          "ca": "Llambilles"
        }
      },
      {
        "code": "091",
        "names": {
          "en": "Llanars",
          "es": "Llanars",
          "ca": "Llanars"
        }
      },
      {
        "code": "092",
        "names": {
          "en": "Llançà",
          "es": "Llançà",
          "ca": "Llançà"
        }
      },
      {
        "code": "093",
        "names": {
          "en": "Llers",
          "es": "Llers",
          "ca": "Llers"
        }
      },
      {
        "code": "094",
        "names": {
          "en": "Llívia",
          "es": "Llívia",
          "ca": "Llívia"
        }
      },
      {
        "code": "095",
        "names": {
          "en": "Lloret de Mar",
          "es": "Lloret de Mar",
          "ca": "Lloret de Mar"
        }
      },
      {
        "code": "096",
        "names": {
          "en": "Llosses, Les",
          "es": "Llosses, Les",
          "ca": "Llosses, Les"
        }
      },
      {
        "code": "102",
        "names": {
          "en": "Maçanet de Cabrenys",
          "es": "Maçanet de Cabrenys",
          "ca": "Maçanet de Cabrenys"
        }
      },
      {
        "code": "103",
        "names": {
          "en": "Maçanet de la Selva",
          "es": "Maçanet de la Selva",
          "ca": "Maçanet de la Selva"
        }
      },
      {
        "code": "097",
        "names": {
          "en": "Madremanya",
          "es": "Madremanya",
          "ca": "Madremanya"
        }
      },
      {
        "code": "098",
        "names": {
          "en": "Maià de Montcal",
          "es": "Maià de Montcal",
          "ca": "Maià de Montcal"
        }
      },
      {
        "code": "100",
        "names": {
          "en": "Masarac i Vilarnadal",
          "es": "Masarac i Vilarnadal",
          "ca": "Masarac i Vilarnadal"
        }
      },
      {
        "code": "101",
        "names": {
          "en": "Massanes",
          "es": "Massanes",
          "ca": "Massanes"
        }
      },
      {
        "code": "099",
        "names": {
          "en": "Meranges",
          "es": "Meranges",
          "ca": "Meranges"
        }
      },
      {
        "code": "105",
        "names": {
          "en": "Mieres",
          "es": "Mieres",
          "ca": "Mieres"
        }
      },
      {
        "code": "106",
        "names": {
          "en": "Mollet de Peralada",
          "es": "Mollet de Peralada",
          "ca": "Mollet de Peralada"
        }
      },
      {
        "code": "107",
        "names": {
          "en": "Molló",
          "es": "Molló",
          "ca": "Molló"
        }
      },
      {
        "code": "109",
        "names": {
          "en": "Montagut i Oix",
          "es": "Montagut i Oix",
          "ca": "Montagut i Oix"
        }
      },
      {
        "code": "110",
        "names": {
          "en": "Mont-ras",
          "es": "Mont-ras",
          "ca": "Mont-ras"
        }
      },
      {
        "code": "111",
        "names": {
          "en": "Navata",
          "es": "Navata",
          "ca": "Navata"
        }
      },
      {
        "code": "112",
        "names": {
          "en": "Ogassa",
          "es": "Ogassa",
          "ca": "Ogassa"
        }
      },
      {
        "code": "114",
        "names": {
          "en": "Olot",
          "es": "Olot",
          "ca": "Olot"
        }
      },
      {
        "code": "115",
        "names": {
          "en": "Ordis",
          "es": "Ordis",
          "ca": "Ordis"
        }
      },
      {
        "code": "116",
        "names": {
          "en": "Osor",
          "es": "Osor",
          "ca": "Osor"
        }
      },
      {
        "code": "117",
        "names": {
          "en": "Palafrugell",
          "es": "Palafrugell",
          "ca": "Palafrugell"
        }
      },
      {
        "code": "118",
        "names": {
          "en": "Palamós",
          "es": "Palamós",
          "ca": "Palamós"
        }
      },
      {
        "code": "119",
        "names": {
          "en": "Palau de Santa Eulàlia",
          "es": "Palau de Santa Eulàlia",
          "ca": "Palau de Santa Eulàlia"
        }
      },
      {
        "code": "121",
        "names": {
          "en": "Palau-sator",
          "es": "Palau-sator",
          "ca": "Palau-sator"
        }
      },
      {
        "code": "120",
        "names": {
          "en": "Palau-saverdera",
          "es": "Palau-saverdera",
          "ca": "Palau-saverdera"
        }
      },
      {
        "code": "123",
        "names": {
          "en": "Palol de Revardit",
          "es": "Palol de Revardit",
          "ca": "Palol de Revardit"
        }
      },
      {
        "code": "124",
        "names": {
          "en": "Pals",
          "es": "Pals",
          "ca": "Pals"
        }
      },
      {
        "code": "125",
        "names": {
          "en": "Pardines",
          "es": "Pardines",
          "ca": "Pardines"
        }
      },
      {
        "code": "126",
        "names": {
          "en": "Parlavà",
          "es": "Parlavà",
          "ca": "Parlavà"
        }
      },
      {
        "code": "128",
        "names": {
          "en": "Pau",
          "es": "Pau",
          "ca": "Pau"
        }
      },
      {
        "code": "129",
        "names": {
          "en": "Pedret i Marzà",
          "es": "Pedret i Marzà",
          "ca": "Pedret i Marzà"
        }
      },
      {
        "code": "130",
        "names": {
          "en": "Pera, La",
          "es": "Pera, La",
          "ca": "Pera, La"
        }
      },
      {
        "code": "132",
        "names": {
          "en": "Peralada",
          "es": "Peralada",
          "ca": "Peralada"
        }
      },
      {
        "code": "133",
        "names": {
          "en": "Planes d'Hostoles, Les",
          "es": "Planes d'Hostoles, Les",
          "ca": "Planes d'Hostoles, Les"
        }
      },
      {
        "code": "134",
        "names": {
          "en": "Planoles",
          "es": "Planoles",
          "ca": "Planoles"
        }
      },
      {
        "code": "135",
        "names": {
          "en": "Pont de Molins",
          "es": "Pont de Molins",
          "ca": "Pont de Molins"
        }
      },
      {
        "code": "136",
        "names": {
          "en": "Pontós",
          "es": "Pontós",
          "ca": "Pontós"
        }
      },
      {
        "code": "137",
        "names": {
          "en": "Porqueres",
          "es": "Porqueres",
          "ca": "Porqueres"
        }
      },
      {
        "code": "140",
        "names": {
          "en": "Port de la Selva, El",
          "es": "Port de la Selva, El",
          "ca": "Port de la Selva, El"
        }
      },
      {
        "code": "138",
        "names": {
          "en": "Portbou",
          "es": "Portbou",
          "ca": "Portbou"
        }
      },
      {
        "code": "139",
        "names": {
          "en": "Preses, Les",
          "es": "Preses, Les",
          "ca": "Preses, Les"
        }
      },
      {
        "code": "141",
        "names": {
          "en": "Puigcerdà",
          "es": "Puigcerdà",
          "ca": "Puigcerdà"
        }
      },
      {
        "code": "142",
        "names": {
          "en": "Quart",
          "es": "Quart",
          "ca": "Quart"
        }
      },
      {
        "code": "043",
        "names": {
          "en": "Queralbs",
          "es": "Queralbs",
          "ca": "Queralbs"
        }
      },
      {
        "code": "143",
        "names": {
          "en": "Rabós",
          "es": "Rabós",
          "ca": "Rabós"
        }
      },
      {
        "code": "144",
        "names": {
          "en": "Regencós",
          "es": "Regencós",
          "ca": "Regencós"
        }
      },
      {
        "code": "145",
        "names": {
          "en": "Ribes de Freser",
          "es": "Ribes de Freser",
          "ca": "Ribes de Freser"
        }
      },
      {
        "code": "146",
        "names": {
          "en": "Riells i Viabrea",
          "es": "Riells i Viabrea",
          "ca": "Riells i Viabrea"
        }
      },
      {
        "code": "147",
        "names": {
          "en": "Ripoll",
          "es": "Ripoll",
          "ca": "Ripoll"
        }
      },
      {
        "code": "148",
        "names": {
          "en": "Riudarenes",
          "es": "Riudarenes",
          "ca": "Riudarenes"
        }
      },
      {
        "code": "149",
        "names": {
          "en": "Riudaura",
          "es": "Riudaura",
          "ca": "Riudaura"
        }
      },
      {
        "code": "150",
        "names": {
          "en": "Riudellots de la Selva",
          "es": "Riudellots de la Selva",
          "ca": "Riudellots de la Selva"
        }
      },
      {
        "code": "151",
        "names": {
          "en": "Riumors",
          "es": "Riumors",
          "ca": "Riumors"
        }
      },
      {
        "code": "152",
        "names": {
          "en": "Roses",
          "es": "Roses",
          "ca": "Roses"
        }
      },
      {
        "code": "153",
        "names": {
          "en": "Rupià",
          "es": "Rupià",
          "ca": "Rupià"
        }
      },
      {
        "code": "154",
        "names": {
          "en": "Sales de Llierca",
          "es": "Sales de Llierca",
          "ca": "Sales de Llierca"
        }
      },
      {
        "code": "155",
        "names": {
          "en": "Salt",
          "es": "Salt",
          "ca": "Salt"
        }
      },
      {
        "code": "157",
        "names": {
          "en": "Sant Andreu Salou",
          "es": "Sant Andreu Salou",
          "ca": "Sant Andreu Salou"
        }
      },
      {
        "code": "183",
        "names": {
          "en": "Sant Aniol de Finestres",
          "es": "Sant Aniol de Finestres",
          "ca": "Sant Aniol de Finestres"
        }
      },
      {
        "code": "158",
        "names": {
          "en": "Sant Climent Sescebes",
          "es": "Sant Climent Sescebes",
          "ca": "Sant Climent Sescebes"
        }
      },
      {
        "code": "159",
        "names": {
          "en": "Sant Feliu de Buixalleu",
          "es": "Sant Feliu de Buixalleu",
          "ca": "Sant Feliu de Buixalleu"
        }
      },
      {
        "code": "160",
        "names": {
          "en": "Sant Feliu de Guíxols",
          "es": "Sant Feliu de Guíxols",
          "ca": "Sant Feliu de Guíxols"
        }
      },
      {
        "code": "161",
        "names": {
          "en": "Sant Feliu de Pallerols",
          "es": "Sant Feliu de Pallerols",
          "ca": "Sant Feliu de Pallerols"
        }
      },
      {
        "code": "162",
        "names": {
          "en": "Sant Ferriol",
          "es": "Sant Ferriol",
          "ca": "Sant Ferriol"
        }
      },
      {
        "code": "163",
        "names": {
          "en": "Sant Gregori",
          "es": "Sant Gregori",
          "ca": "Sant Gregori"
        }
      },
      {
        "code": "164",
        "names": {
          "en": "Sant Hilari Sacalm",
          "es": "Sant Hilari Sacalm",
          "ca": "Sant Hilari Sacalm"
        }
      },
      {
        "code": "165",
        "names": {
          "en": "Sant Jaume de Llierca",
          "es": "Sant Jaume de Llierca",
          "ca": "Sant Jaume de Llierca"
        }
      },
      {
        "code": "167",
        "names": {
          "en": "Sant Joan de les Abadesses",
          "es": "Sant Joan de les Abadesses",
          "ca": "Sant Joan de les Abadesses"
        }
      },
      {
        "code": "168",
        "names": {
          "en": "Sant Joan de Mollet",
          "es": "Sant Joan de Mollet",
          "ca": "Sant Joan de Mollet"
        }
      },
      {
        "code": "185",
        "names": {
          "en": "Sant Joan les Fonts",
          "es": "Sant Joan les Fonts",
          "ca": "Sant Joan les Fonts"
        }
      },
      {
        "code": "166",
        "names": {
          "en": "Sant Jordi Desvalls",
          "es": "Sant Jordi Desvalls",
          "ca": "Sant Jordi Desvalls"
        }
      },
      {
        "code": "169",
        "names": {
          "en": "Sant Julià de Ramis",
          "es": "Sant Julià de Ramis",
          "ca": "Sant Julià de Ramis"
        }
      },
      {
        "code": "903",
        "names": {
          "en": "Sant Julià del Llor i Bonmatí",
          "es": "Sant Julià del Llor i Bonmatí",
          "ca": "Sant Julià del Llor i Bonmatí"
        }
      },
      {
        "code": "171",
        "names": {
          "en": "Sant Llorenç de la Muga",
          "es": "Sant Llorenç de la Muga",
          "ca": "Sant Llorenç de la Muga"
        }
      },
      {
        "code": "172",
        "names": {
          "en": "Sant Martí de Llémena",
          "es": "Sant Martí de Llémena",
          "ca": "Sant Martí de Llémena"
        }
      },
      {
        "code": "173",
        "names": {
          "en": "Sant Martí Vell",
          "es": "Sant Martí Vell",
          "ca": "Sant Martí Vell"
        }
      },
      {
        "code": "174",
        "names": {
          "en": "Sant Miquel de Campmajor",
          "es": "Sant Miquel de Campmajor",
          "ca": "Sant Miquel de Campmajor"
        }
      },
      {
        "code": "175",
        "names": {
          "en": "Sant Miquel de Fluvià",
          "es": "Sant Miquel de Fluvià",
          "ca": "Sant Miquel de Fluvià"
        }
      },
      {
        "code": "176",
        "names": {
          "en": "Sant Mori",
          "es": "Sant Mori",
          "ca": "Sant Mori"
        }
      },
      {
        "code": "177",
        "names": {
          "en": "Sant Pau de Segúries",
          "es": "Sant Pau de Segúries",
          "ca": "Sant Pau de Segúries"
        }
      },
      {
        "code": "178",
        "names": {
          "en": "Sant Pere Pescador",
          "es": "Sant Pere Pescador",
          "ca": "Sant Pere Pescador"
        }
      },
      {
        "code": "180",
        "names": {
          "en": "Santa Coloma de Farners",
          "es": "Santa Coloma de Farners",
          "ca": "Santa Coloma de Farners"
        }
      },
      {
        "code": "181",
        "names": {
          "en": "Santa Cristina d'Aro",
          "es": "Santa Cristina d'Aro",
          "ca": "Santa Cristina d'Aro"
        }
      },
      {
        "code": "182",
        "names": {
          "en": "Santa Llogaia d'Àlguema",
          "es": "Santa Llogaia d'Àlguema",
          "ca": "Santa Llogaia d'Àlguema"
        }
      },
      {
        "code": "184",
        "names": {
          "en": "Santa Pau",
          "es": "Santa Pau",
          "ca": "Santa Pau"
        }
      },
      {
        "code": "186",
        "names": {
          "en": "Sarrià de Ter",
          "es": "Sarrià de Ter",
          "ca": "Sarrià de Ter"
        }
      },
      {
        "code": "187",
        "names": {
          "en": "Saus, Camallera i Llampaies",
          "es": "Saus, Camallera i Llampaies",
          "ca": "Saus, Camallera i Llampaies"
        }
      },
      {
        "code": "188",
        "names": {
          "en": "Selva de Mar, La",
          "es": "Selva de Mar, La",
          "ca": "Selva de Mar, La"
        }
      },
      {
        "code": "190",
        "names": {
          "en": "Serinyà",
          "es": "Serinyà",
          "ca": "Serinyà"
        }
      },
      {
        "code": "191",
        "names": {
          "en": "Serra de Daró",
          "es": "Serra de Daró",
          "ca": "Serra de Daró"
        }
      },
      {
        "code": "192",
        "names": {
          "en": "Setcases",
          "es": "Setcases",
          "ca": "Setcases"
        }
      },
      {
        "code": "193",
        "names": {
          "en": "Sils",
          "es": "Sils",
          "ca": "Sils"
        }
      },
      {
        "code": "052",
        "names": {
          "en": "Siurana",
          "es": "Siurana",
          "ca": "Siurana"
        }
      },
      {
        "code": "194",
        "names": {
          "en": "Susqueda",
          "es": "Susqueda",
          "ca": "Susqueda"
        }
      },
      {
        "code": "195",
        "names": {
          "en": "Tallada d'Empordà, La",
          "es": "Tallada d'Empordà, La",
          "ca": "Tallada d'Empordà, La"
        }
      },
      {
        "code": "196",
        "names": {
          "en": "Terrades",
          "es": "Terrades",
          "ca": "Terrades"
        }
      },
      {
        "code": "197",
        "names": {
          "en": "Torrent",
          "es": "Torrent",
          "ca": "Torrent"
        }
      },
      {
        "code": "198",
        "names": {
          "en": "Torroella de Fluvià",
          "es": "Torroella de Fluvià",
          "ca": "Torroella de Fluvià"
        }
      },
      {
        "code": "199",
        "names": {
          "en": "Torroella de Montgrí",
          "es": "Torroella de Montgrí",
          "ca": "Torroella de Montgrí"
        }
      },
      {
        "code": "200",
        "names": {
          "en": "Tortellà",
          "es": "Tortellà",
          "ca": "Tortellà"
        }
      },
      {
        "code": "201",
        "names": {
          "en": "Toses",
          "es": "Toses",
          "ca": "Toses"
        }
      },
      {
        "code": "202",
        "names": {
          "en": "Tossa de Mar",
          "es": "Tossa de Mar",
          "ca": "Tossa de Mar"
        }
      },
      {
        "code": "204",
        "names": {
          "en": "Ullà",
          "es": "Ullà",
          "ca": "Ullà"
        }
      },
      {
        "code": "205",
        "names": {
          "en": "Ullastret",
          "es": "Ullastret",
          "ca": "Ullastret"
        }
      },
      {
        "code": "203",
        "names": {
          "en": "Ultramort",
          "es": "Ultramort",
          "ca": "Ultramort"
        }
      },
      {
        "code": "206",
        "names": {
          "en": "Urús",
          "es": "Urús",
          "ca": "Urús"
        }
      },
      {
        "code": "014",
        "names": {
          "en": "Vajol, La",
          "es": "Vajol, La",
          "ca": "Vajol, La"
        }
      },
      {
        "code": "208",
        "names": {
          "en": "Vall de Bianya, La",
          "es": "Vall de Bianya, La",
          "ca": "Vall de Bianya, La"
        }
      },
      {
        "code": "207",
        "names": {
          "en": "Vall d'en Bas, La",
          "es": "Vall d'en Bas, La",
          "ca": "Vall d'en Bas, La"
        }
      },
      {
        "code": "170",
        "names": {
          "en": "Vallfogona de Ripollès",
          "es": "Vallfogona de Ripollès",
          "ca": "Vallfogona de Ripollès"
        }
      },
      {
        "code": "209",
        "names": {
          "en": "Vall-llobrega",
          "es": "Vall-llobrega",
          "ca": "Vall-llobrega"
        }
      },
      {
        "code": "210",
        "names": {
          "en": "Ventalló",
          "es": "Ventalló",
          "ca": "Ventalló"
        }
      },
      {
        "code": "211",
        "names": {
          "en": "Verges",
          "es": "Verges",
          "ca": "Verges"
        }
      },
      {
        "code": "212",
        "names": {
          "en": "Vidrà",
          "es": "Vidrà",
          "ca": "Vidrà"
        }
      },
      {
        "code": "213",
        "names": {
          "en": "Vidreres",
          "es": "Vidreres",
          "ca": "Vidreres"
        }
      },
      {
        "code": "214",
        "names": {
          "en": "Vilabertran",
          "es": "Vilabertran",
          "ca": "Vilabertran"
        }
      },
      {
        "code": "215",
        "names": {
          "en": "Vilablareix",
          "es": "Vilablareix",
          "ca": "Vilablareix"
        }
      },
      {
        "code": "217",
        "names": {
          "en": "Viladamat",
          "es": "Viladamat",
          "ca": "Viladamat"
        }
      },
      {
        "code": "216",
        "names": {
          "en": "Viladasens",
          "es": "Viladasens",
          "ca": "Viladasens"
        }
      },
      {
        "code": "218",
        "names": {
          "en": "Vilademuls",
          "es": "Vilademuls",
          "ca": "Vilademuls"
        }
      },
      {
        "code": "220",
        "names": {
          "en": "Viladrau",
          "es": "Viladrau",
          "ca": "Viladrau"
        }
      },
      {
        "code": "221",
        "names": {
          "en": "Vilafant",
          "es": "Vilafant",
          "ca": "Vilafant"
        }
      },
      {
        "code": "223",
        "names": {
          "en": "Vilajuïga",
          "es": "Vilajuïga",
          "ca": "Vilajuïga"
        }
      },
      {
        "code": "224",
        "names": {
          "en": "Vilallonga de Ter",
          "es": "Vilallonga de Ter",
          "ca": "Vilallonga de Ter"
        }
      },
      {
        "code": "225",
        "names": {
          "en": "Vilamacolum",
          "es": "Vilamacolum",
          "ca": "Vilamacolum"
        }
      },
      {
        "code": "226",
        "names": {
          "en": "Vilamalla",
          "es": "Vilamalla",
          "ca": "Vilamalla"
        }
      },
      {
        "code": "227",
        "names": {
          "en": "Vilamaniscle",
          "es": "Vilamaniscle",
          "ca": "Vilamaniscle"
        }
      },
      {
        "code": "228",
        "names": {
          "en": "Vilanant",
          "es": "Vilanant",
          "ca": "Vilanant"
        }
      },
      {
        "code": "230",
        "names": {
          "en": "Vila-sacra",
          "es": "Vila-sacra",
          "ca": "Vila-sacra"
        }
      },
      {
        "code": "222",
        "names": {
          "en": "Vilaür",
          "es": "Vilaür",
          "ca": "Vilaür"
        }
      },
      {
        "code": "233",
        "names": {
          "en": "Vilobí d'Onyar",
          "es": "Vilobí d'Onyar",
          "ca": "Vilobí d'Onyar"
        }
      },
      {
        "code": "232",
        "names": {
          "en": "Vilopriu",
          "es": "Vilopriu",
          "ca": "Vilopriu"
        }
      }
    ],
    "shelters": [
      {
        "id": "3",
        "name": "Piscina municipal de Peralada",
        "address": "C. Aragó",
        "latitude": 42.3119038,
        "longitude": 3.01379,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "20",
        "name": "Abacus Cooperativa",
        "address": "Rda. Sant Antoni Maria Claret, 39-41, 17002 Girona",
        "latitude": 41.98498253,
        "longitude": 2.82300466,
        "openHours": "dl. a dv. 09:30 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "26",
        "name": "Casal Cívic i Comunitari Salt - les Bernardes",
        "address": "Pl. de la Diputació, 2",
        "latitude": 41.9759048,
        "longitude": 2.7885998,
        "openHours": "dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "29",
        "name": "Claustre de l'Hospici",
        "address": "C. de l'Hospici, 8",
        "latitude": 42.18135414,
        "longitude": 2.48950113,
        "openHours": "Fins al 15/08: dl. 08:00 - 15:00 | dl. a dv. 08:00 - 20:00 | ds. i dg. 11:00 - 14:00 i 17:00 - 20:00 || Fins al 01/09: dl. 08:00 - 15:00 | dt. a dv. 08:00 - 18:00 | ds. i dg. 11:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "34",
        "name": "Local social Empordanet",
        "address": "C. Figueres, s/n",
        "latitude": 42.08287526,
        "longitude": 3.05850142,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "42",
        "name": "Centre cívic",
        "address": "C. Tramuntana, 1",
        "latitude": 42.3084179,
        "longitude": 3.14871642,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "49",
        "name": "Parc del Xiprer",
        "address": "Rda. del xiprer, 1",
        "latitude": 42.18297924,
        "longitude": 2.4702314,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "61",
        "name": "Biblioteca Ramon Vidal - Can Cambó",
        "address": "C. Major, 13",
        "latitude": 42.19941772,
        "longitude": 2.69888205,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "73",
        "name": "Biblioteca de Banyoles",
        "address": "C. Llibertat, 155",
        "latitude": 42.12375512,
        "longitude": 2.76306577,
        "openHours": "dl. 16:00 - 20:00 | dt., dc. i dj. 10:30 - 14:00 i 16:00 - 20:00 | dv. 10:30 - 14:00 || Vacances del 12 al 16 d'agost",
        "hasWater": false
      },
      {
        "id": "80",
        "name": "Pavelló municipal",
        "address": "Ctra. Vella",
        "latitude": 42.03321122,
        "longitude": 2.73418311,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "84",
        "name": "Casal d'avis",
        "address": "Pg. de la Torre, s/n",
        "latitude": 41.96238668,
        "longitude": 2.7380545,
        "openHours": "13:00 - 20:00 i 10:00 - 13:00",
        "hasWater": true
      },
      {
        "id": "85",
        "name": "Escola Àgora",
        "address": "Pg. Ramon Berenguer II, 4 17005 Girona",
        "latitude": 41.97116915,
        "longitude": 2.81013778,
        "openHours": "dl. a dv. 18:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "86",
        "name": "Església parroquial de Sant Narcís",
        "address": "Pl. Assumpció, 18",
        "latitude": 41.97536399,
        "longitude": 2.81071131,
        "openHours": "08:30 - 10:30",
        "hasWater": true
      },
      {
        "id": "89",
        "name": "Antigues escoles de Regencós",
        "address": "C. Torres Jonama, 3",
        "latitude": 41.95297079,
        "longitude": 3.17129221,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "91",
        "name": "Museu del cinema de Girona (zona vestíbul i sales d'exposicions temporals)",
        "address": "C. de la Séquia, 1, 17001 Girona",
        "latitude": 41.98381651,
        "longitude": 2.82325239,
        "openHours": "dl. a ds.10:00 - 19:00 | dg. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "101",
        "name": "Centre cívic Punt de Trobada",
        "address": "Pl. Onze de Setembre, s/n",
        "latitude": 42.32758966,
        "longitude": 3.0939555,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "107",
        "name": "Plaça del Pla de Dalt",
        "address": "C. Tartana",
        "latitude": 42.18297924,
        "longitude": 2.4702314,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "119",
        "name": "Centre cívic Pla de Palau",
        "address": "C. Saragossa, 27, 17002 Girona",
        "latitude": 41.97117832,
        "longitude": 2.81904264,
        "openHours": "dl. a dv. 09:00 - 13:00 i 16:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "120",
        "name": "Oficina de Turisme Can Rovira",
        "address": "Pl. del Dr. Robert",
        "latitude": 41.87964847,
        "longitude": 2.50941409,
        "openHours": "dl. a ds. 10:00 - 13:00 i 16:00 - 19:00 | dg. i festius 10:00 - 13:30",
        "hasWater": false
      },
      {
        "id": "121",
        "name": "Piscina municipal Ernest Lluch",
        "address": "C. Girona, 3",
        "latitude": 42.21956201,
        "longitude": 2.74627713,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "127",
        "name": "Jardins d'en Pablito",
        "address": "Jdins. d'en Pablito",
        "latitude": 41.97720089,
        "longitude": 2.8239443,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "144",
        "name": "Sala de la societat La Fraternal",
        "address": "Pl. del Carme, 1",
        "latitude": 42.39072451,
        "longitude": 3.00081304,
        "openHours": "09:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "145",
        "name": "Centre social",
        "address": "C. de l'Empordà, 14",
        "latitude": 42.21803233,
        "longitude": 2.90900186,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "146",
        "name": "Parc dels Ocells",
        "address": "Rda. de les Mates",
        "latitude": 42.1922121,
        "longitude": 2.50866438,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "149",
        "name": "Centre Social",
        "address": "C. Vicens Vives, 1 1r pis - 17458 Fornells de la Selva",
        "latitude": 41.93435189,
        "longitude": 2.81204352,
        "openHours": "10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "153",
        "name": "Piscina municipal",
        "address": "Camí de la Serreta, s/n",
        "latitude": 42.317288,
        "longitude": 2.10071462,
        "openHours": "10:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "159",
        "name": "Teatre de Rupià",
        "address": "C. Indústria, 2",
        "latitude": 42.0201328,
        "longitude": 3.0114381,
        "openHours": "08:00 - 14:00 (en alerta PROCICAT)",
        "hasWater": true
      },
      {
        "id": "161",
        "name": "Llar de jubilats",
        "address": "C. Anselm Clavé, 19",
        "latitude": 41.86522243,
        "longitude": 2.66370272,
        "openHours": "17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "165",
        "name": "Plaça Cruyff Court Andreu Fontàs/ barri Canaleta",
        "address": "Pl. Cruyff Court Andreu Fontàs",
        "latitude": 42.12469162,
        "longitude": 2.76993171,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "193",
        "name": "Biblioteca municipal",
        "address": "C. de Sant Martí, 18",
        "latitude": 41.91583194,
        "longitude": 3.16436512,
        "openHours": "dl. a dv. 10:00 - 13:30 i 16:00 - 19:30 | ds. 10:00 - 13:30",
        "hasWater": false
      },
      {
        "id": "201",
        "name": "Sala Cavallerisses (Ajuntament de Caldes de Malavella)",
        "address": "Pl. de l'Ajuntament, 20",
        "latitude": 41.83899472,
        "longitude": 2.80945001,
        "openHours": "dl., dt., dc. i dv. 08:30 - 14:30 | dj. 08:30 - 14:30 i 16:00 - 18:30",
        "hasWater": true
      },
      {
        "id": "207",
        "name": "Parc de les bisaroques",
        "address": "Av. Sant Jordi, 48",
        "latitude": 42.18104521,
        "longitude": 2.49724857,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "217",
        "name": "Plaça de Bonavista",
        "address": "Pl. de Bonavista",
        "latitude": 42.1650696,
        "longitude": 2.47760583,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "235",
        "name": "Biblioteca Emília Xargay",
        "address": "Pl. Catalunya, 1",
        "latitude": 42.01091,
        "longitude": 2.49194,
        "openHours": "dl. i dj. 09:00 - 13:00 i  15:30 - 19:30 | dt., dc. i dv. 09:30 - 13:00",
        "hasWater": true
      },
      {
        "id": "263",
        "name": "Casal Cívic i Comunitari Figueres - Bon Pastor",
        "address": "C. del Doctor Barraquer, 1",
        "latitude": 42.2642114,
        "longitude": 2.9448596,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "272",
        "name": "Emd",
        "address": "C. del Port, 25, 17258 L'Estartit, Girona",
        "latitude": 42.05489127,
        "longitude": 3.20142155,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "285",
        "name": "Casal de Bonavista",
        "address": "C. Viola, 24",
        "latitude": 42.16343416,
        "longitude": 2.47687927,
        "openHours": "dl. a ds. 14:00 - 18:00",
        "hasWater": false
      },
      {
        "id": "288",
        "name": "Edifici de serveis",
        "address": "C. La Selva, 17-19",
        "latitude": 42.36251702,
        "longitude": 3.15353688,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "291",
        "name": "Piscina municipal de Molló",
        "address": "Ptge. del Serrat, 3",
        "latitude": 42.34553476,
        "longitude": 2.40451678,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "300",
        "name": "Piscina municipal de Vilopriu",
        "address": "Zona esportiva, s/n, 17466 Vilopriu",
        "latitude": 42.14912006,
        "longitude": 2.9895998,
        "openHours": "10:00 - 17:30",
        "hasWater": true
      },
      {
        "id": "313",
        "name": "Teatre Sindicat De Lladó",
        "address": "Pl. Major, 2",
        "latitude": 42.24793446,
        "longitude": 2.81389114,
        "openHours": "12:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "333",
        "name": "Biblioteca municipal",
        "address": "C. Pati, 2",
        "latitude": 42.18213526,
        "longitude": 2.48935825,
        "openHours": "dl. a dv. 09:30 - 13:30 i 16:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "346",
        "name": "Espai cívic Can Gibert del Pla",
        "address": "C. Taga, 4, 17006 Girona",
        "latitude": 41.97156559,
        "longitude": 2.80711284,
        "openHours": "Indefinit || Agost tancat",
        "hasWater": false
      },
      {
        "id": "351",
        "name": "Casal de barri de Can Puig",
        "address": "C. Figueres, 47",
        "latitude": 42.18206045,
        "longitude": 2.79145058,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "352",
        "name": "Local social d'All",
        "address": "C. Major, s/n, 17539 All",
        "latitude": 42.39850243,
        "longitude": 1.84085434,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "360",
        "name": "Biblioteca Jaume Vicens i Vives",
        "address": "C. de Girona, 22-30",
        "latitude": 42.26371064,
        "longitude": 3.17657,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "380",
        "name": "Parc del Migdia",
        "address": "C. de Pau Vila i Dinarès, 17003 Girona",
        "latitude": 41.97356121,
        "longitude": 2.81793983,
        "openHours": "08:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "387",
        "name": "Local social de Jafre",
        "address": "Zona del Padró",
        "latitude": 42.07518572,
        "longitude": 3.01153362,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "395",
        "name": "Piscina municipal",
        "address": "C. 11 de setembre",
        "latitude": 42.41266,
        "longitude": 2.87354,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "396",
        "name": "Centre cívic Sant Gregori",
        "address": "C. Rocacorba, 2",
        "latitude": 41.99023881,
        "longitude": 2.7602864,
        "openHours": "09:00 - 12:00 i 15:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "399",
        "name": "Centre Cívic De Viladamat",
        "address": "Pl. de l'1 d'octubre, 1",
        "latitude": 42.13258299,
        "longitude": 3.0743858,
        "openHours": "08:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "407",
        "name": "Antic Dispensari - Local entitats",
        "address": "Plta. de l'1 d'octubre, 1",
        "latitude": 42.06051686,
        "longitude": 3.04676076,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "420",
        "name": "Parc de Pequín (davant supermercat Carrefour)",
        "address": "Av. de Santa Coloma, 74",
        "latitude": 42.16971576,
        "longitude": 2.47737692,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "429",
        "name": "Parc Nou",
        "address": "Av. de Santa Coloma, 43",
        "latitude": 42.17156132,
        "longitude": 2.47990946,
        "openHours": "08:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "433",
        "name": "Teatre-Casino municipal",
        "address": "C. de Mossèn Cinto Verdaguer, 11",
        "latitude": 41.83589524,
        "longitude": 2.8090881,
        "openHours": "18:00 - 20:00 || Excepte 3,4 i 5 d'agost: 12:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "436",
        "name": "Centre cívic",
        "address": "C. Mendez Nuñez, 2",
        "latitude": 42.42588714,
        "longitude": 3.16038533,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "442",
        "name": "Sala polivalent de Jafre",
        "address": "Pl. Major, 1",
        "latitude": 42.07206682,
        "longitude": 3.0107577,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "449",
        "name": "Biblioteca Soledat Ridaura i Feixas",
        "address": "Pl. del Doctor Gravalosa, 4",
        "latitude": 41.92885922,
        "longitude": 2.51205134,
        "openHours": "dl., dt., dj. i dv. 15:30 - 19:30 | dc. 10:00 - 13:00 i 15:30 - 19:30",
        "hasWater": false
      },
      {
        "id": "455",
        "name": "Sala d'oci-sala polivalent",
        "address": "Pda. 1 d'octubre, s/n",
        "latitude": 42.12607777,
        "longitude": 2.68417867,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "465",
        "name": "Parc de la Moixina",
        "address": "Ctra. de la moixina, 1",
        "latitude": 42.16491472,
        "longitude": 2.48685184,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "468",
        "name": "Parc l'Empordanet",
        "address": "C. Figueres, s/n",
        "latitude": 42.08340162,
        "longitude": 3.05827649,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "473",
        "name": "Parc del Dr. Zamenhof",
        "address": "C. del Compositor Serra",
        "latitude": 42.18839776,
        "longitude": 2.49972939,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "476",
        "name": "Centre Social i Espai Juvenil",
        "address": "C. de Dalt, 8",
        "latitude": 42.01957852,
        "longitude": 2.93070963,
        "openHours": "15:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "478",
        "name": "Parc de la Faja",
        "address": "C. de la Ferradura, 1",
        "latitude": 42.18451919,
        "longitude": 2.46386336,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "485",
        "name": "Jardins i parc dels pisos de la Caixa",
        "address": "Ptge. dels pisos de la Caixa",
        "latitude": 42.17620642,
        "longitude": 2.48377373,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "490",
        "name": "Pavelló els Saioners",
        "address": "Av. Salvador Espriu",
        "latitude": 41.85716128,
        "longitude": 2.66395142,
        "openHours": "09:00 - 17:00",
        "hasWater": true
      },
      {
        "id": "504",
        "name": "Passeig Arqueològic",
        "address": "Pg. Arqueològic",
        "latitude": 41.98822954,
        "longitude": 2.82678441,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "523",
        "name": "Local social",
        "address": "Rbla. de l'Esglèsia",
        "latitude": 41.880751,
        "longitude": 3.12595799,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "526",
        "name": "Espai de joc familiar C.C. La Fàbrica",
        "address": "Ctra. de Juià, 46",
        "latitude": 42.02675545,
        "longitude": 2.87408911,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "537",
        "name": "Sala polivalent",
        "address": "C. de Tor, 1",
        "latitude": 42.10232719,
        "longitude": 3.08330863,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "566",
        "name": "Museu Darder",
        "address": "Pl. dels estudis, 2",
        "latitude": 42.11930919,
        "longitude": 2.76506978,
        "openHours": "dt. a dg. 10:30 - 14:00",
        "hasWater": false
      },
      {
        "id": "569",
        "name": "Biblioteca Josep Fontbernat i Verdaguer",
        "address": "Pl. de les Nacions, 10",
        "latitude": 41.96367981,
        "longitude": 2.73764038,
        "openHours": "08:00 - 15:00 i 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "579",
        "name": "Museu d'Història dels Jueus (vestíbul)",
        "address": "C. de la Força 8, 17004 Girona",
        "latitude": 41.98614738,
        "longitude": 2.82463485,
        "openHours": "dt. a ds. 10:00 - 19:00 | dl., dg. i festius 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "586",
        "name": "Piscina municipal",
        "address": "Av. Mas Oriol, s/n",
        "latitude": 42.30949365,
        "longitude": 3.14466326,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "592",
        "name": "Cafeteria de la residència Palafrugell Gent Gran",
        "address": "Av. Mestre Josep Bonay i Vidal, 15",
        "latitude": 41.92264959,
        "longitude": 3.16948144,
        "openHours": "dl. a dv. 09:00 - 16:00 | ds., dg. i festius 09:00 - 15:30",
        "hasWater": true
      },
      {
        "id": "603",
        "name": "Sala La Llar",
        "address": "C. Gran, 26, Edifici 1 d'octubre, 17476 Garrigàs",
        "latitude": 42.1909072,
        "longitude": 2.954752,
        "openHours": "15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "627",
        "name": "Plaça de les Rodes",
        "address": "Pl. de les rodes",
        "latitude": 42.11808599,
        "longitude": 2.7617097,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "632",
        "name": "Font de l'Arbre",
        "address": "Camí de la Font de l'Arbre",
        "latitude": 41.95250774,
        "longitude": 3.02996244,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "638",
        "name": "Local social",
        "address": "C. Orient, s/n - Zona esportiva",
        "latitude": 42.08243058,
        "longitude": 3.09588494,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "645",
        "name": "Museu dels Sants",
        "address": "C. Joaquim Vayreda, 9",
        "latitude": 42.17989308,
        "longitude": 2.48900407,
        "openHours": "dt. a dv. 10:00 - 13:00 | ds. 11:00 - 14:00 i 16:00 - 19:00 | dg. i festius 11:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "658",
        "name": "Centre cívic Ter",
        "address": "C. Can Sunyer, 46, 17007 Girona",
        "latitude": 41.99397547,
        "longitude": 2.80881092,
        "openHours": "dl. a dv. 09:00 - 13:00 i 16:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "666",
        "name": "Casal de barri de la Farga",
        "address": "C. Barcelona, 58",
        "latitude": 42.11500611,
        "longitude": 2.7725514,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "667",
        "name": "Sala polivalent",
        "address": "C. Garrigàs, 4",
        "latitude": 42.17391562,
        "longitude": 2.96432076,
        "openHours": "09:00 - 24:00",
        "hasWater": true
      },
      {
        "id": "690",
        "name": "Museu de la Mediterrània",
        "address": "C. d'Ullà, 31, 17257 Torroella de Montgrí, Girona",
        "latitude": 42.04151932,
        "longitude": 3.12463842,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "700",
        "name": "Passeig de Sant Roc i Fonts de Sant Roc",
        "address": "Pg. de Sant Roc",
        "latitude": 42.17357444,
        "longitude": 2.47357496,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "718",
        "name": "Piscines municipals de Breda",
        "address": "Av. Catalunya, 46",
        "latitude": 41.74685199,
        "longitude": 2.56384435,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "720",
        "name": "Centre cívic Pedret",
        "address": "C. Pedret, 152-156, 17007 Girona",
        "latitude": 41.99723561,
        "longitude": 2.82470673,
        "openHours": "dl. a dj. 16:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "721",
        "name": "Biblioteca Joan Rigau i Sala",
        "address": "C. Orient, 18",
        "latitude": 41.78849327,
        "longitude": 2.78100251,
        "openHours": "10:00 - 13:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "761",
        "name": "Piscina municipal d'Osor",
        "address": "Pg. de la Piscina, s/n, 17161 Osor, Girona",
        "latitude": 41.94739183,
        "longitude": 2.55913052,
        "openHours": "11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "766",
        "name": "Espai cràter",
        "address": "C. Macarnau, 55",
        "latitude": 42.16343416,
        "longitude": 2.47687927,
        "openHours": "dt. a ds. 10:00 - 14:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "772",
        "name": "Alfolí Museu de L'Escala",
        "address": "C. Alfolí, 6",
        "latitude": 42.07206,
        "longitude": 3.07531,
        "openHours": "10:00 - 13.00 i 17:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "781",
        "name": "El Polivalent",
        "address": "C. DR. Joher, s/n",
        "latitude": 42.07039443,
        "longitude": 2.95344764,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "785",
        "name": "Sala de plens Ajuntament de Torrent",
        "address": "Pl. Ajuntament, 1",
        "latitude": 41.95197275,
        "longitude": 3.12813517,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "790",
        "name": "Pavelló la Nòria",
        "address": "Pg. la Nòria",
        "latitude": 41.86000454,
        "longitude": 2.66161134,
        "openHours": "09:00 - 17:00",
        "hasWater": true
      },
      {
        "id": "806",
        "name": "Parc de la Devesa",
        "address": "Pg. de la Devesa, 38, 17007 Girona",
        "latitude": 41.98763788,
        "longitude": 2.81557407,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "807",
        "name": "Firal d'Olot",
        "address": "Firal-Firalet",
        "latitude": 42.1830364,
        "longitude": 2.48704984,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "811",
        "name": "El passeig Marimon Asprer",
        "address": "Pg. Marimon Asprer",
        "latitude": 41.96221026,
        "longitude": 3.03774645,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "817",
        "name": "Biblioteca Just M. Casero",
        "address": "Pl. de l'Om, 1, 17007 Girona",
        "latitude": 42.01247562,
        "longitude": 2.82522842,
        "openHours": "dt. 15:30 - 20:00 | dl., dc., dj. i dv. 10:00 - 14:00 i 15:30 - 20:00  || Tancat del 28 d'agost al 3 de setembre",
        "hasWater": false
      },
      {
        "id": "832",
        "name": "Parc Carrer Esparg a l'Hostal del Sol",
        "address": "C. Esparg",
        "latitude": 42.19311465,
        "longitude": 2.47774361,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "838",
        "name": "Esglèsia parroquial del Mercadal",
        "address": "C. Obra, 6",
        "latitude": 41.98555454,
        "longitude": 2.83137536,
        "openHours": "08:30 - 13:00",
        "hasWater": false
      },
      {
        "id": "841",
        "name": "La Font de l'Alemany",
        "address": "Rbla. Catalunya",
        "latitude": 41.86605807,
        "longitude": 2.70072365,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "842",
        "name": "Rambla de Benavent, Jardins del mirador de la pubilla",
        "address": "Av. Sant Jordi, 51",
        "latitude": 42.17846957,
        "longitude": 2.49570793,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "846",
        "name": "Centre cívic Santa Eugènia",
        "address": "C. Santa Eugènia, 146, 17006 Girona",
        "latitude": 41.97801237,
        "longitude": 2.80697762,
        "openHours": "dl. a dv. 09:00 - 13:00 i 16:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "854",
        "name": "Parc de Matalosquer",
        "address": "C. Madrid, 220",
        "latitude": 42.16807921,
        "longitude": 2.47308456,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "863",
        "name": "Local social 1 d'octubre",
        "address": "C. Montseny, 1",
        "latitude": 41.76667433,
        "longitude": 2.6519036,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "883",
        "name": "Mercat del Lleó",
        "address": "Pl. Calvet i Rubalcaba, 15,  17002 Girona",
        "latitude": 41.97982048,
        "longitude": 2.82382294,
        "openHours": "dl. a dv. 07:00 - 14:00 | ds. i vigílies 07:00 - 14:30",
        "hasWater": false
      },
      {
        "id": "885",
        "name": "Local jove La Torre",
        "address": "Pg. de la Torre, s/n",
        "latitude": 41.96103968,
        "longitude": 2.73792977,
        "openHours": "17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "892",
        "name": "Font transitable Països Catalans",
        "address": "C. Raval de Mar amb C. Joaquim Ruyra",
        "latitude": 41.879374,
        "longitude": 3.126593,
        "openHours": "11:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "894",
        "name": "Biblioteca municipal",
        "address": "Ctra. de Juià, 46",
        "latitude": 42.03071685,
        "longitude": 2.87377689,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "896",
        "name": "Jardins de Torre Maria",
        "address": "C. Aigüeta, 17",
        "latitude": 41.96257672,
        "longitude": 3.0360942,
        "openHours": "10:00 - 14:00 i 16:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "897",
        "name": "Arxiu municipal de Girona",
        "address": "Plta. de l'Institut Vell, 1, 17004 Girona",
        "latitude": 41.98715957,
        "longitude": 2.82503781,
        "openHours": "dl. a dv. 08:30 - 14:30",
        "hasWater": false
      },
      {
        "id": "900",
        "name": "Centre municipal d'Educació",
        "address": "C. Bruguerol, 12",
        "latitude": 41.91516347,
        "longitude": 3.17226334,
        "openHours": "dl. a dv. 09:00 - 13:00",
        "hasWater": false
      },
      {
        "id": "906",
        "name": "Biblioteca Francesc Ferrer i Guàrdia",
        "address": "C. de la Llibertat, 6",
        "latitude": 41.83869116,
        "longitude": 2.80972652,
        "openHours": "dl. a dc. 16:00 - 20:00 | dj. i dv.: 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "908",
        "name": "Biblioteca Joan Vinyoli",
        "address": "Pg. Sant Salvador, 1",
        "latitude": 41.86163819,
        "longitude": 2.66365454,
        "openHours": "10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "931",
        "name": "Piscina municipal",
        "address": "C. Torrent dels Agustins, s/n",
        "latitude": 42.42031493,
        "longitude": 1.88125142,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "942",
        "name": "Piscina municipal de Roses",
        "address": "Ctra. del Mas Oliva, 39",
        "latitude": 42.26940231,
        "longitude": 3.18128841,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "943",
        "name": "Espai 1 d'octubre",
        "address": "Pl. U d'Ocutbre, 1",
        "latitude": 42.1773793515853,
        "longitude": 2.79543657,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "946",
        "name": "Piscina municipal",
        "address": "Av. Sant Jordi, 209",
        "latitude": 42.16715121,
        "longitude": 2.48037536,
        "openHours": "09:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "957",
        "name": "Parc d'Arturo Simón",
        "address": "C. de la Garrinada",
        "latitude": 42.19226951,
        "longitude": 2.48715056,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "962",
        "name": "Casa de cultura",
        "address": "Pl. Major, 3",
        "latitude": 42.36362576,
        "longitude": 3.1521153,
        "openHours": "09:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "974",
        "name": "Casal Cívic i Comunitari Girona - Montilivi",
        "address": "C. del Doctor Josep Ametller Viñas, 56",
        "latitude": 41.6862232,
        "longitude": 2.0832848,
        "openHours": "dl. a dv. 09:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "979",
        "name": "Can Ribotic",
        "address": "C. Perelló, 124",
        "latitude": 41.95228524,
        "longitude": 2.7936114,
        "openHours": "dl. a dv. 09:00 - 13:00 | dl., dt. i dc. 15:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "984",
        "name": "Biblioteca Ernest Lluch",
        "address": "C. Saragossa, 27, 17003 Girona",
        "latitude": 41.97109572,
        "longitude": 2.81950838,
        "openHours": "dt. 15:30 - 20:00 | dl., dc., dj. i dv. 10:00 - 14:00 i 15:30 - 20:00  || Tancat del 21 al 27 d'agost",
        "hasWater": false
      },
      {
        "id": "991",
        "name": "Biblioteca Mar de Llibres",
        "address": "C. de Guillem de Montgrí, 31, 17258 L'Estartit, Girona",
        "latitude": 42.05299038,
        "longitude": 3.19647026,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "995",
        "name": "Refugi climàtic del cami del Cementiri",
        "address": "Camí del Cementiri, s/n, Regencòs",
        "latitude": 41.95313206,
        "longitude": 3.16648264,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1000",
        "name": "Casal de jubilats de Residencial Parc",
        "address": "C. Xiprer, 20",
        "latitude": 41.78180186,
        "longitude": 2.70209733,
        "openHours": "dl. a ds. 16:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "1006",
        "name": "Centre cívic El Trull",
        "address": "Pl. Major, 4",
        "latitude": 42.26832756,
        "longitude": 2.84745429,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1024",
        "name": "Parc de les Mòres / Parc Espunya",
        "address": "Ronda Sometent, 17",
        "latitude": 42.17548162,
        "longitude": 2.48868809,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1037",
        "name": "Punt de lectura Ibañez Escofet",
        "address": "C. Major, 8",
        "latitude": 42.37355551,
        "longitude": 2.92079081,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1040",
        "name": "Piscina municipal de Maçanet de la Selva",
        "address": "Av. Passeig Sant Llorenç, 1",
        "latitude": 41.77599851,
        "longitude": 2.72952897,
        "openHours": "dl. a dg. 11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1041",
        "name": "Casa de Cultura Sant Hilari Sacalm",
        "address": "Pl. del Doctor Gravalosa, 4",
        "latitude": 41.87885502,
        "longitude": 2.50983935,
        "openHours": "dl., dc. i dv. 10:00 - 13:00 i 16:00 - 19:00 | dt. i dj. 16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1046",
        "name": "Casal Cívic i Comunitari Banyoles",
        "address": "C. de Josep Maria Bohigas i Masoliver, 19",
        "latitude": 42.1188999,
        "longitude": 2.7613251,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | ds. 10:00 - 21:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1059",
        "name": "Sala d'espera OAMR",
        "address": "Pl. del Vi, 1, 17004 Girona",
        "latitude": 41.98357097,
        "longitude": 2.82473135,
        "openHours": "dl. a dv. 15:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1062",
        "name": "Centre cívic Sant Narcís",
        "address": "Pl. Assumpció, 26-27, 17005 Girona",
        "latitude": 41.97539263,
        "longitude": 2.81142888,
        "openHours": "dl. a dv. 09:00 - 13:00 i 16:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1063",
        "name": "Piscina municipal De La Tallada D'empordà",
        "address": "Ctra. Figueres, s/n",
        "latitude": 42.08324257,
        "longitude": 3.05903465,
        "openHours": "10:00 - 14:00 i 15:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1072",
        "name": "Parc del Pic del Bac",
        "address": "C. Alforja, 4",
        "latitude": 42.18546222,
        "longitude": 2.47262102,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1079",
        "name": "Centre cívic Pont Major",
        "address": "C. Pont Major, 67-73, 17007 Girona",
        "latitude": 42.01238244,
        "longitude": 2.8254044,
        "openHours": "dl. a dv. 09:00 - 13:00 i 16:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1093",
        "name": "Prat Rodó",
        "address": "Pg. de la riera, s/n",
        "latitude": 41.81679747,
        "longitude": 2.51240888,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1103",
        "name": "Biblioteca Salvador Allende",
        "address": "C. de Baix, 2, 17006 Girona",
        "latitude": 41.97873294,
        "longitude": 2.80677017,
        "openHours": "dt. 15:30 - 20:00 | dl., dc., dj. i dv. 10:00 - 14:00 i 15:30 a 20:00",
        "hasWater": false
      },
      {
        "id": "1105",
        "name": "Piscina municipal Ernest Lluch",
        "address": "C. Girona, 3",
        "latitude": 42.21933975,
        "longitude": 2.7459502,
        "openHours": "11:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1112",
        "name": "Plaça de la Pau, Barri de la Farga",
        "address": "Pl. de la Pau",
        "latitude": 42.11496132,
        "longitude": 2.77318934,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1114",
        "name": "La Caseta de fusta",
        "address": "Pg. Lluís Maria Vidal, 1",
        "latitude": 42.12151898,
        "longitude": 2.75808085,
        "openHours": "10:00 - 02:00",
        "hasWater": false
      },
      {
        "id": "1125",
        "name": "Piscina municipal",
        "address": "C. de l'educació i l'esport, s/n",
        "latitude": 42.2242055,
        "longitude": 2.86519996,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1132",
        "name": "Casal gent gran can Ponac",
        "address": "C. de la Fàbrica, 31",
        "latitude": 42.02763733,
        "longitude": 2.87593168,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1149",
        "name": "Piscina municipal de Vilajuïga",
        "address": "Zona esportiva Mas Bartret",
        "latitude": 42.33509168,
        "longitude": 3.09421128,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1160",
        "name": "Parc de Miquel Martí Pol",
        "address": "Pont de Palau",
        "latitude": 42.18282922,
        "longitude": 2.49459035,
        "openHours": "Indefinti",
        "hasWater": true
      },
      {
        "id": "1166",
        "name": "Llar de jubilats La Fraternal",
        "address": "Av. Montserrat, 20",
        "latitude": 41.96719705,
        "longitude": 2.62188538,
        "openHours": "11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1188",
        "name": "Casa Rosa",
        "address": "C. de Vall-Llobera, 4",
        "latitude": 41.83847579,
        "longitude": 2.80858726,
        "openHours": "dt., dj., dv. i ds. 08:00 - 20:30 | dc. 08:00 - 21:00 | dg. 08:00 - 18:00",
        "hasWater": false
      },
      {
        "id": "1191",
        "name": "Biblioteca Llar dels Jubilats",
        "address": "Pl. Escoles, 5",
        "latitude": 42.122377,
        "longitude": 3.13141,
        "openHours": "09:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1196",
        "name": "Centre cívic",
        "address": "C. Mar, 13",
        "latitude": 42.31087439,
        "longitude": 3.06596447,
        "openHours": "09:00 - 12:00 i 15:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1208",
        "name": "Casal de barri Mas Palau",
        "address": "C. Sant Narcís, 12",
        "latitude": 42.12532229,
        "longitude": 2.76694862,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1218",
        "name": "Seu Social Santa Coloma Residencial",
        "address": "Rbla. Catalunya, 42",
        "latitude": 41.86735621,
        "longitude": 2.69749988,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1224",
        "name": "Socioteca",
        "address": "C. Dr. Messeguer - Pl. U d'octubre",
        "latitude": 42.07147689,
        "longitude": 2.95313365,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1229",
        "name": "Sala Llevant",
        "address": "C. de la Creu, 13",
        "latitude": 42.22364065,
        "longitude": 2.86198998,
        "openHours": "08:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1230",
        "name": "Museu d'Història de Girona (vestíbul)",
        "address": "C. de la Força, 27, 17004 Girona",
        "latitude": 41.98706798,
        "longitude": 2.82618017,
        "openHours": "dt. a ds. 10:30 - 18.30 | dg. i festius 10:30 - 13:30",
        "hasWater": false
      },
      {
        "id": "1277",
        "name": "Soterrani de la Catedral",
        "address": "Pl. Catedral, s/n",
        "latitude": 41.98779927,
        "longitude": 2.8263022,
        "openHours": "09:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1288",
        "name": "Casal Cívic i Comunitari Olot",
        "address": "C. del Bisbe Lorenzana, 2",
        "latitude": 41.864698,
        "longitude": 1.8568671,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1293",
        "name": "Jardí Mossèn Lluís Planella",
        "address": "C. dels Clavells, 14",
        "latitude": 42.18168566,
        "longitude": 2.47720037,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1303",
        "name": "Casal Cívic i Comunitari Blanes - Benet Ribas",
        "address": "Pl. d'Espanya, 3",
        "latitude": 41.6746178,
        "longitude": 2.7900147,
        "openHours": "Juliol: dl. a dv. 09:00 - 13:30 i 15:00 - 21:00 | ds. 10:00 - 13:30 i 15:00 - 21:00 | dg. 10:00 - 14:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1304",
        "name": "Biblioteca (Can Massegú)",
        "address": "C. dels Àngels, 1A",
        "latitude": 42.01980578,
        "longitude": 2.93045855,
        "openHours": "10:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1308",
        "name": "La Sala",
        "address": "Ctra. GIV-5238  km 1",
        "latitude": 42.22915535,
        "longitude": 2.81950988,
        "openHours": "dl., dt., dj. i dv. 11:00 - 16:00 i 18:00 - Indefinit | ds. 18:00 - 00:00 | dc. i dg. tancat",
        "hasWater": true
      },
      {
        "id": "1315",
        "name": "Espai Canet",
        "address": "Ctra. de l'espai Canet, 1",
        "latitude": 42.05258455,
        "longitude": 3.0656274,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1318",
        "name": "Museu del Suro de Catalunya",
        "address": "C. Begur, 15",
        "latitude": 41.91851458,
        "longitude": 3.16519368,
        "openHours": "dl. a dv. 10:00 - 14:00 i 17:00 - 20:00 | dg. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1349",
        "name": "Piscina municipal la Nòria",
        "address": "Pg. la Nòria",
        "latitude": 41.85971107,
        "longitude": 2.66150905,
        "openHours": "11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1359",
        "name": "Àrea recreativa Tossols Basil",
        "address": "C. Sant Narcís, 32",
        "latitude": 42.17505648,
        "longitude": 2.47037611,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1370",
        "name": "Sala Nova",
        "address": "C. Francesc Macià, 3",
        "latitude": 42.07244521,
        "longitude": 2.95134898,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1371",
        "name": "Piscina municipal",
        "address": "Parc de Sant Guillem",
        "latitude": 42.46022899,
        "longitude": 1.98102865,
        "openHours": "11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1374",
        "name": "Bòlit. Centre d'art contemporani",
        "address": "Pl. del Pou Rodó, 7-9 17004 Girona",
        "latitude": 41.98871219,
        "longitude": 2.82561201,
        "openHours": "dc. 10:00 - 14:00 | dj. i dv. 10:00 - 14:00 i 17:00 - 19:00 | ds: 11:00 - 14:00 i 17:00 - 19:00 | dg. i festius 11:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1381",
        "name": "Biblioteca Carles Fontserè",
        "address": "C. Jaume Balmes, 27",
        "latitude": 42.10372786,
        "longitude": 2.77647244,
        "openHours": "dl. i dj. 10:00 - 13:00 | dl. a dv. 16:00 - 20:00 | ds. 10:00 - 13:00",
        "hasWater": true
      },
      {
        "id": "1391",
        "name": "Centre cívic Barri Vell - Mercadal",
        "address": "C. Cort Reial, 7, 17004 Girona",
        "latitude": 41.98475435,
        "longitude": 2.82498114,
        "openHours": "dl. a dv. 09:00 - 13:00 i 16:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1396",
        "name": "Biblioteca Antònia Adroher",
        "address": "C. Can Sunyer, 46 (Taialà) 17007 Girona",
        "latitude": 41.99387891,
        "longitude": 2.80936853,
        "openHours": "dl., dc., dj. i dv. 09:00 - 14:00 i 15:30 - 20:00 | dt. 15:30 - 20:00 | ds. 09:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1407",
        "name": "Esglèsia parroquial de Sant Narcís",
        "address": "Pl. Assumpció, 18",
        "latitude": 41.97536399,
        "longitude": 2.81071131,
        "openHours": "08:30 - 10:30",
        "hasWater": true
      },
      {
        "id": "1416",
        "name": "Casal de barri de Sant Pere",
        "address": "C. Maria Montesori, s/n",
        "latitude": 42.1110772,
        "longitude": 2.76777015,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1437",
        "name": "Centre cívic",
        "address": "C. Dalt, 24",
        "latitude": 42.04805685,
        "longitude": 3.11329879,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1447",
        "name": "La Pèrgola De Marenyà",
        "address": "Pl. President Macià, Marenyà",
        "latitude": 42.09059059,
        "longitude": 3.04822147,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1448",
        "name": "Local Consell de la gent gran",
        "address": "Pl. Onze de Setembre, 11",
        "latitude": 41.91829899,
        "longitude": 3.16421269,
        "openHours": "16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1450",
        "name": "Plaça del barri de Sant Miquel",
        "address": "Av. Rei Jaume II, 57",
        "latitude": 42.18738407,
        "longitude": 2.4953439,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1451",
        "name": "Piscina municipal",
        "address": "Zona Esportiva de Vilallonga de Ter (prop Ctra. GIV-5264)",
        "latitude": 42.33126416,
        "longitude": 2.30919195,
        "openHours": "09:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1462",
        "name": "Jardí Carrer Macarnau (cementiri)",
        "address": "C. Macarnau, 46",
        "latitude": 42.18512143,
        "longitude": 2.48638002,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1469",
        "name": "Parc de Sant Salvador",
        "address": "Parc de Sant Salvador",
        "latitude": 41.85796309,
        "longitude": 2.66042441,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1472",
        "name": "Ajuntament de Llançà",
        "address": "Av. Europa, 37",
        "latitude": 42.36600502,
        "longitude": 3.15439518,
        "openHours": "08:00 -15:00",
        "hasWater": true
      },
      {
        "id": "1474",
        "name": "Caseta De Fusta",
        "address": "Estany de Banyoles, 17820 Banyoles, Girona",
        "latitude": 42.13073612,
        "longitude": 2.75992693,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1482",
        "name": "Piscina municipal",
        "address": "Trav. Marroc, 5",
        "latitude": 41.95294995,
        "longitude": 2.79353799,
        "openHours": "10:30 - 20:30",
        "hasWater": true
      },
      {
        "id": "1489",
        "name": "Biblioteca Julià Cutiller",
        "address": "C. Lleó I, 2",
        "latitude": 41.82681554,
        "longitude": 2.8963298,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1490",
        "name": "Zona arbrada del pàrquing del CAP",
        "address": "C. de Marcel Ralló",
        "latitude": 41.96269175,
        "longitude": 3.03502405,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1495",
        "name": "La Mercè Girona",
        "address": "Pujada de la Mercè, 12, 17004 Girona",
        "latitude": 41.98189528,
        "longitude": 2.82530771,
        "openHours": "dl. a dv. 09:00 - 14:00 i 16:00 - 21:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1500",
        "name": "Sala Galà",
        "address": "C. del Molí, 9, 17244 Cassà de la Selva, Girona",
        "latitude": 41.88906137,
        "longitude": 2.87517145,
        "openHours": "09:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "1506",
        "name": "Casal de gent gran de Can Blat",
        "address": "C. Montsolis, 6-18",
        "latitude": 41.87981372,
        "longitude": 2.50915264,
        "openHours": "dl. a dv. 14:00 - 19:00 | dg. 15:00 - 21:00 (quan hi ha ball)",
        "hasWater": true
      },
      {
        "id": "1510",
        "name": "Casal de gent gran",
        "address": "C. Cabrafiga, 15",
        "latitude": 42.36350002,
        "longitude": 3.15399889,
        "openHours": "09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1518",
        "name": "Sala Mestre Ramon Tubau",
        "address": "C. de la placeta, 3",
        "latitude": 42.25470036,
        "longitude": 2.88988496,
        "openHours": "09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1530",
        "name": "Escola Josep Dalmau Carles",
        "address": "C. Taga, 1, 17006 Girona",
        "latitude": 41.97167595,
        "longitude": 2.80596648,
        "openHours": "dl. a dv. 18:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "1531",
        "name": "Biblioteca municipal de Maçanet de la Selva",
        "address": "C. Cabrera, 12",
        "latitude": 41.77790052,
        "longitude": 2.73121496,
        "openHours": "Juny: dt. a dv. 09:00 - 13:00 i 16:00 - 20:00 i ds. 10:00 - 13:00 | Juliol i agost: dl. a dv. 10:00 - 13:00 i dl. i dc. 16:00 - 20:00 || Tancat les setmanes del 12 i 19 d'agost",
        "hasWater": true
      },
      {
        "id": "1534",
        "name": "Biblioteca Pere Blasi",
        "address": "C. de la Porta Nova, 54, 17257 Torroella de Montgrí, Girona",
        "latitude": 42.04072163,
        "longitude": 3.12453147,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1535",
        "name": "Piscina Caldes De Malavella",
        "address": "C. de Caldes de Malavella, s/n",
        "latitude": 41.8388576,
        "longitude": 2.80072005,
        "openHours": "dl. a d. 11:30 – 20:30 | dv. a dg. 10:30 – 20:00",
        "hasWater": true
      },
      {
        "id": "1540",
        "name": "Piscina municipal d'Espolla",
        "address": "C. Figueres, 18",
        "latitude": 42.39305609,
        "longitude": 2.99773974,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1544",
        "name": "Piscina municipal",
        "address": "C. Sant Baldiri",
        "latitude": 42.27014629,
        "longitude": 2.84741268,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1551",
        "name": "Piscina municipal",
        "address": "Camí de la Camparra, 4, Riudarenes",
        "latitude": 41.819645,
        "longitude": 2.723792,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1558",
        "name": "Piscina municipal",
        "address": "C. Orient, 8",
        "latitude": 42.37306453,
        "longitude": 2.92274011,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1565",
        "name": "Passeig Basàltic",
        "address": "C. de Terrassa, 1",
        "latitude": 42.18316827,
        "longitude": 2.4946218,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1598",
        "name": "Local social",
        "address": "C. de Can Ponç, 2",
        "latitude": 42.09453246,
        "longitude": 2.76653499,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1601",
        "name": "Porxos de Can Laporta",
        "address": "C. Major, 2",
        "latitude": 42.4159,
        "longitude": 2.87393,
        "openHours": "09:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1602",
        "name": "Biblioteca Víctor Català",
        "address": "Pl. Víctor Català, 10",
        "latitude": 42.125845,
        "longitude": 3.132564,
        "openHours": "10:00 - 13:00 i 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1603",
        "name": "Casal dels jubilats del Poble",
        "address": "C. Dolors, 48",
        "latitude": 41.77841248,
        "longitude": 2.73437546,
        "openHours": "dl. a dv. 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1614",
        "name": "Piscina muncipal",
        "address": "C. Sant Pere, 12",
        "latitude": 42.31652275,
        "longitude": 3.11830582,
        "openHours": "09:00 - 14:00 i 15:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1615",
        "name": "Centre cívc",
        "address": "C. Torroella, s/n",
        "latitude": 42.03767904,
        "longitude": 3.03604433,
        "openHours": "dl. a dv. 16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1618",
        "name": "Sala Congesta",
        "address": "C. Mendez Nuñez, 19",
        "latitude": 42.42604726,
        "longitude": 3.16194408,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1625",
        "name": "Bar El Social",
        "address": "C. Dr. Messeguer, s/n",
        "latitude": 42.07150128,
        "longitude": 2.95327246,
        "openHours": "08:00 - 22:00",
        "hasWater": false
      },
      {
        "id": "1642",
        "name": "Parc de Domeny",
        "address": "Parc de Domeny",
        "latitude": 41.98972731,
        "longitude": 2.80017964,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1648",
        "name": "Parc 8 de març",
        "address": "Av. de Josep Irla, 11",
        "latitude": 41.95657056,
        "longitude": 3.03908368,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1665",
        "name": "Les Escoles",
        "address": "Pl. de les Escoles, 1",
        "latitude": 42.03954247,
        "longitude": 2.99831402,
        "openHours": "10:30 - 16:30",
        "hasWater": false
      },
      {
        "id": "1671",
        "name": "Espai cívic Mercadal",
        "address": "Pl. Jordi de Sant Jordi, 1, 17001 Girona",
        "latitude": 41.98492097,
        "longitude": 2.82280004,
        "openHours": "dl. a dv. 09:00 - 13:00 i 15:00 - 20:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1673",
        "name": "Sala de ball",
        "address": "Pl. dels donants, s/n",
        "latitude": 42.1030954,
        "longitude": 3.08599195,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1687",
        "name": "Parc de Vista Alegre",
        "address": "Parc de Vista Alegre",
        "latitude": 41.97715179,
        "longitude": 2.82600594,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1710",
        "name": "Plaça Clarà",
        "address": "Pl. Clarà",
        "latitude": 42.18046,
        "longitude": 2.48507,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1711",
        "name": "Espai jove",
        "address": "C. Rafael Estela, 18",
        "latitude": 42.36376906,
        "longitude": 3.15431874,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1716",
        "name": "Església parroquial del Mercadal",
        "address": "C. Obra, 6",
        "latitude": 41.98555454,
        "longitude": 2.83137536,
        "openHours": "08:30 - 13:00",
        "hasWater": false
      },
      {
        "id": "1722",
        "name": "Centre cívic",
        "address": "Pl. Catalunya, s/n",
        "latitude": 42.08732289,
        "longitude": 2.98443797,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1728",
        "name": "Casal de Tor",
        "address": "C. del Corriol, 8",
        "latitude": 42.08888378,
        "longitude": 3.06698958,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1730",
        "name": "Font Pudosa",
        "address": "Àrea de picnic Font Pudosa",
        "latitude": 42.36531384,
        "longitude": 2.97985351,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1737",
        "name": "Sala de plens de l'ajuntament d'Isòvol",
        "address": "Pl. Major d'All, 2, 17539 All",
        "latitude": 42.39759943,
        "longitude": 1.83703781,
        "openHours": "dl. a dv. 09:00 - 17:00",
        "hasWater": true
      },
      {
        "id": "1752",
        "name": "Parc de les Mates",
        "address": "C. del Mestre Vives, 30",
        "latitude": 42.19295067,
        "longitude": 2.50307291,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1756",
        "name": "Casal Cívic i Comunitari Figueres - Empordà",
        "address": "C. de Joan Subias i Galté, s/n",
        "latitude": 42.2650288,
        "longitude": 2.9208005,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | ds. 10:00 - 13:30 i 16:00 - 21:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1760",
        "name": "Sala d'actes Can Roscada",
        "address": "Trv. del primer d'octubre de 2017, 2",
        "latitude": 41.88839665,
        "longitude": 2.74275567,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      }
    ]
  },
  {
    "code": "25",
    "names": {
      "en": "Lleida",
      "es": "Lleida",
      "ca": "Lleida"
    },
    "cities": [
      {
        "code": "001",
        "names": {
          "en": "Abella de la Conca",
          "es": "Abella de la Conca",
          "ca": "Abella de la Conca"
        }
      },
      {
        "code": "002",
        "names": {
          "en": "Àger",
          "es": "Àger",
          "ca": "Àger"
        }
      },
      {
        "code": "003",
        "names": {
          "en": "Agramunt",
          "es": "Agramunt",
          "ca": "Agramunt"
        }
      },
      {
        "code": "038",
        "names": {
          "en": "Aitona",
          "es": "Aitona",
          "ca": "Aitona"
        }
      },
      {
        "code": "004",
        "names": {
          "en": "Alamús, Els",
          "es": "Alamús, Els",
          "ca": "Alamús, Els"
        }
      },
      {
        "code": "005",
        "names": {
          "en": "Alàs i Cerc",
          "es": "Alàs i Cerc",
          "ca": "Alàs i Cerc"
        }
      },
      {
        "code": "006",
        "names": {
          "en": "Albagés, L'",
          "es": "Albagés, L'",
          "ca": "Albagés, L'"
        }
      },
      {
        "code": "007",
        "names": {
          "en": "Albatàrrec",
          "es": "Albatàrrec",
          "ca": "Albatàrrec"
        }
      },
      {
        "code": "008",
        "names": {
          "en": "Albesa",
          "es": "Albesa",
          "ca": "Albesa"
        }
      },
      {
        "code": "009",
        "names": {
          "en": "Albi, L'",
          "es": "Albi, L'",
          "ca": "Albi, L'"
        }
      },
      {
        "code": "010",
        "names": {
          "en": "Alcanó",
          "es": "Alcanó",
          "ca": "Alcanó"
        }
      },
      {
        "code": "011",
        "names": {
          "en": "Alcarràs",
          "es": "Alcarràs",
          "ca": "Alcarràs"
        }
      },
      {
        "code": "012",
        "names": {
          "en": "Alcoletge",
          "es": "Alcoletge",
          "ca": "Alcoletge"
        }
      },
      {
        "code": "013",
        "names": {
          "en": "Alfarràs",
          "es": "Alfarràs",
          "ca": "Alfarràs"
        }
      },
      {
        "code": "014",
        "names": {
          "en": "Alfés",
          "es": "Alfés",
          "ca": "Alfés"
        }
      },
      {
        "code": "015",
        "names": {
          "en": "Algerri",
          "es": "Algerri",
          "ca": "Algerri"
        }
      },
      {
        "code": "016",
        "names": {
          "en": "Alguaire",
          "es": "Alguaire",
          "ca": "Alguaire"
        }
      },
      {
        "code": "017",
        "names": {
          "en": "Alins",
          "es": "Alins",
          "ca": "Alins"
        }
      },
      {
        "code": "019",
        "names": {
          "en": "Almacelles",
          "es": "Almacelles",
          "ca": "Almacelles"
        }
      },
      {
        "code": "020",
        "names": {
          "en": "Almatret",
          "es": "Almatret",
          "ca": "Almatret"
        }
      },
      {
        "code": "021",
        "names": {
          "en": "Almenar",
          "es": "Almenar",
          "ca": "Almenar"
        }
      },
      {
        "code": "022",
        "names": {
          "en": "Alòs de Balaguer",
          "es": "Alòs de Balaguer",
          "ca": "Alòs de Balaguer"
        }
      },
      {
        "code": "023",
        "names": {
          "en": "Alpicat",
          "es": "Alpicat",
          "ca": "Alpicat"
        }
      },
      {
        "code": "024",
        "names": {
          "en": "Alt Àneu",
          "es": "Alt Àneu",
          "ca": "Alt Àneu"
        }
      },
      {
        "code": "027",
        "names": {
          "en": "Anglesola",
          "es": "Anglesola",
          "ca": "Anglesola"
        }
      },
      {
        "code": "029",
        "names": {
          "en": "Arbeca",
          "es": "Arbeca",
          "ca": "Arbeca"
        }
      },
      {
        "code": "031",
        "names": {
          "en": "Arres",
          "es": "Arres",
          "ca": "Arres"
        }
      },
      {
        "code": "032",
        "names": {
          "en": "Arsèguel",
          "es": "Arsèguel",
          "ca": "Arsèguel"
        }
      },
      {
        "code": "033",
        "names": {
          "en": "Artesa de Lleida",
          "es": "Artesa de Lleida",
          "ca": "Artesa de Lleida"
        }
      },
      {
        "code": "034",
        "names": {
          "en": "Artesa de Segre",
          "es": "Artesa de Segre",
          "ca": "Artesa de Segre"
        }
      },
      {
        "code": "036",
        "names": {
          "en": "Aspa",
          "es": "Aspa",
          "ca": "Aspa"
        }
      },
      {
        "code": "037",
        "names": {
          "en": "Avellanes i Santa Linya, Les",
          "es": "Avellanes i Santa Linya, Les",
          "ca": "Avellanes i Santa Linya, Les"
        }
      },
      {
        "code": "039",
        "names": {
          "en": "Baix Pallars",
          "es": "Baix Pallars",
          "ca": "Baix Pallars"
        }
      },
      {
        "code": "040",
        "names": {
          "en": "Balaguer",
          "es": "Balaguer",
          "ca": "Balaguer"
        }
      },
      {
        "code": "041",
        "names": {
          "en": "Barbens",
          "es": "Barbens",
          "ca": "Barbens"
        }
      },
      {
        "code": "042",
        "names": {
          "en": "Baronia de Rialb, La",
          "es": "Baronia de Rialb, La",
          "ca": "Baronia de Rialb, La"
        }
      },
      {
        "code": "044",
        "names": {
          "en": "Bassella",
          "es": "Bassella",
          "ca": "Bassella"
        }
      },
      {
        "code": "045",
        "names": {
          "en": "Bausen",
          "es": "Bausen",
          "ca": "Bausen"
        }
      },
      {
        "code": "046",
        "names": {
          "en": "Belianes",
          "es": "Belianes",
          "ca": "Belianes"
        }
      },
      {
        "code": "170",
        "names": {
          "en": "Bellaguarda",
          "es": "Bellaguarda",
          "ca": "Bellaguarda"
        }
      },
      {
        "code": "047",
        "names": {
          "en": "Bellcaire d'Urgell",
          "es": "Bellcaire d'Urgell",
          "ca": "Bellcaire d'Urgell"
        }
      },
      {
        "code": "048",
        "names": {
          "en": "Bell-lloc d'Urgell",
          "es": "Bell-lloc d'Urgell",
          "ca": "Bell-lloc d'Urgell"
        }
      },
      {
        "code": "049",
        "names": {
          "en": "Bellmunt d'Urgell",
          "es": "Bellmunt d'Urgell",
          "ca": "Bellmunt d'Urgell"
        }
      },
      {
        "code": "050",
        "names": {
          "en": "Bellpuig",
          "es": "Bellpuig",
          "ca": "Bellpuig"
        }
      },
      {
        "code": "051",
        "names": {
          "en": "Bellver de Cerdanya",
          "es": "Bellver de Cerdanya",
          "ca": "Bellver de Cerdanya"
        }
      },
      {
        "code": "052",
        "names": {
          "en": "Bellvís",
          "es": "Bellvís",
          "ca": "Bellvís"
        }
      },
      {
        "code": "053",
        "names": {
          "en": "Benavent de Segrià",
          "es": "Benavent de Segrià",
          "ca": "Benavent de Segrià"
        }
      },
      {
        "code": "055",
        "names": {
          "en": "Biosca",
          "es": "Biosca",
          "ca": "Biosca"
        }
      },
      {
        "code": "057",
        "names": {
          "en": "Bòrdes, Es",
          "es": "Bòrdes, Es",
          "ca": "Bòrdes, Es"
        }
      },
      {
        "code": "058",
        "names": {
          "en": "Borges Blanques, Les",
          "es": "Borges Blanques, Les",
          "ca": "Borges Blanques, Les"
        }
      },
      {
        "code": "059",
        "names": {
          "en": "Bossòst",
          "es": "Bossòst",
          "ca": "Bossòst"
        }
      },
      {
        "code": "056",
        "names": {
          "en": "Bovera",
          "es": "Bovera",
          "ca": "Bovera"
        }
      },
      {
        "code": "060",
        "names": {
          "en": "Cabanabona",
          "es": "Cabanabona",
          "ca": "Cabanabona"
        }
      },
      {
        "code": "061",
        "names": {
          "en": "Cabó",
          "es": "Cabó",
          "ca": "Cabó"
        }
      },
      {
        "code": "062",
        "names": {
          "en": "Camarasa",
          "es": "Camarasa",
          "ca": "Camarasa"
        }
      },
      {
        "code": "063",
        "names": {
          "en": "Canejan",
          "es": "Canejan",
          "ca": "Canejan"
        }
      },
      {
        "code": "904",
        "names": {
          "en": "Castell de Mur",
          "es": "Castell de Mur",
          "ca": "Castell de Mur"
        }
      },
      {
        "code": "064",
        "names": {
          "en": "Castellar de la Ribera",
          "es": "Castellar de la Ribera",
          "ca": "Castellar de la Ribera"
        }
      },
      {
        "code": "067",
        "names": {
          "en": "Castelldans",
          "es": "Castelldans",
          "ca": "Castelldans"
        }
      },
      {
        "code": "068",
        "names": {
          "en": "Castellnou de Seana",
          "es": "Castellnou de Seana",
          "ca": "Castellnou de Seana"
        }
      },
      {
        "code": "069",
        "names": {
          "en": "Castelló de Farfanya",
          "es": "Castelló de Farfanya",
          "ca": "Castelló de Farfanya"
        }
      },
      {
        "code": "070",
        "names": {
          "en": "Castellserà",
          "es": "Castellserà",
          "ca": "Castellserà"
        }
      },
      {
        "code": "071",
        "names": {
          "en": "Cava",
          "es": "Cava",
          "ca": "Cava"
        }
      },
      {
        "code": "072",
        "names": {
          "en": "Cervera",
          "es": "Cervera",
          "ca": "Cervera"
        }
      },
      {
        "code": "073",
        "names": {
          "en": "Cervià de les Garrigues",
          "es": "Cervià de les Garrigues",
          "ca": "Cervià de les Garrigues"
        }
      },
      {
        "code": "074",
        "names": {
          "en": "Ciutadilla",
          "es": "Ciutadilla",
          "ca": "Ciutadilla"
        }
      },
      {
        "code": "075",
        "names": {
          "en": "Clariana de Cardener",
          "es": "Clariana de Cardener",
          "ca": "Clariana de Cardener"
        }
      },
      {
        "code": "076",
        "names": {
          "en": "Cogul, El",
          "es": "Cogul, El",
          "ca": "Cogul, El"
        }
      },
      {
        "code": "077",
        "names": {
          "en": "Coll de Nargó",
          "es": "Coll de Nargó",
          "ca": "Coll de Nargó"
        }
      },
      {
        "code": "163",
        "names": {
          "en": "Coma i la Pedra, La",
          "es": "Coma i la Pedra, La",
          "ca": "Coma i la Pedra, La"
        }
      },
      {
        "code": "161",
        "names": {
          "en": "Conca de Dalt",
          "es": "Conca de Dalt",
          "ca": "Conca de Dalt"
        }
      },
      {
        "code": "078",
        "names": {
          "en": "Corbins",
          "es": "Corbins",
          "ca": "Corbins"
        }
      },
      {
        "code": "079",
        "names": {
          "en": "Cubells",
          "es": "Cubells",
          "ca": "Cubells"
        }
      },
      {
        "code": "081",
        "names": {
          "en": "Espluga Calba, L'",
          "es": "Espluga Calba, L'",
          "ca": "Espluga Calba, L'"
        }
      },
      {
        "code": "082",
        "names": {
          "en": "Espot",
          "es": "Espot",
          "ca": "Espot"
        }
      },
      {
        "code": "088",
        "names": {
          "en": "Estamariu",
          "es": "Estamariu",
          "ca": "Estamariu"
        }
      },
      {
        "code": "085",
        "names": {
          "en": "Estaràs",
          "es": "Estaràs",
          "ca": "Estaràs"
        }
      },
      {
        "code": "086",
        "names": {
          "en": "Esterri d'Àneu",
          "es": "Esterri d'Àneu",
          "ca": "Esterri d'Àneu"
        }
      },
      {
        "code": "087",
        "names": {
          "en": "Esterri de Cardós",
          "es": "Esterri de Cardós",
          "ca": "Esterri de Cardós"
        }
      },
      {
        "code": "089",
        "names": {
          "en": "Farrera",
          "es": "Farrera",
          "ca": "Farrera"
        }
      },
      {
        "code": "908",
        "names": {
          "en": "Fígols i Alinyà",
          "es": "Fígols i Alinyà",
          "ca": "Fígols i Alinyà"
        }
      },
      {
        "code": "092",
        "names": {
          "en": "Floresta, La",
          "es": "Floresta, La",
          "ca": "Floresta, La"
        }
      },
      {
        "code": "093",
        "names": {
          "en": "Fondarella",
          "es": "Fondarella",
          "ca": "Fondarella"
        }
      },
      {
        "code": "094",
        "names": {
          "en": "Foradada",
          "es": "Foradada",
          "ca": "Foradada"
        }
      },
      {
        "code": "096",
        "names": {
          "en": "Fuliola, La",
          "es": "Fuliola, La",
          "ca": "Fuliola, La"
        }
      },
      {
        "code": "097",
        "names": {
          "en": "Fulleda",
          "es": "Fulleda",
          "ca": "Fulleda"
        }
      },
      {
        "code": "098",
        "names": {
          "en": "Gavet de la Conca",
          "es": "Gavet de la Conca",
          "ca": "Gavet de la Conca"
        }
      },
      {
        "code": "912",
        "names": {
          "en": "Gimenells i el Pla de la Font",
          "es": "Gimenells i el Pla de la Font",
          "ca": "Gimenells i el Pla de la Font"
        }
      },
      {
        "code": "099",
        "names": {
          "en": "Golmés",
          "es": "Golmés",
          "ca": "Golmés"
        }
      },
      {
        "code": "100",
        "names": {
          "en": "Gósol",
          "es": "Gósol",
          "ca": "Gósol"
        }
      },
      {
        "code": "101",
        "names": {
          "en": "Granadella, La",
          "es": "Granadella, La",
          "ca": "Granadella, La"
        }
      },
      {
        "code": "102",
        "names": {
          "en": "Granja d'Escarp, La",
          "es": "Granja d'Escarp, La",
          "ca": "Granja d'Escarp, La"
        }
      },
      {
        "code": "103",
        "names": {
          "en": "Granyanella",
          "es": "Granyanella",
          "ca": "Granyanella"
        }
      },
      {
        "code": "105",
        "names": {
          "en": "Granyena de les Garrigues",
          "es": "Granyena de les Garrigues",
          "ca": "Granyena de les Garrigues"
        }
      },
      {
        "code": "104",
        "names": {
          "en": "Granyena de Segarra",
          "es": "Granyena de Segarra",
          "ca": "Granyena de Segarra"
        }
      },
      {
        "code": "109",
        "names": {
          "en": "Guimerà",
          "es": "Guimerà",
          "ca": "Guimerà"
        }
      },
      {
        "code": "903",
        "names": {
          "en": "Guingueta d'Àneu, La",
          "es": "Guingueta d'Àneu, La",
          "ca": "Guingueta d'Àneu, La"
        }
      },
      {
        "code": "110",
        "names": {
          "en": "Guissona",
          "es": "Guissona",
          "ca": "Guissona"
        }
      },
      {
        "code": "111",
        "names": {
          "en": "Guixers",
          "es": "Guixers",
          "ca": "Guixers"
        }
      },
      {
        "code": "115",
        "names": {
          "en": "Isona i Conca Dellà",
          "es": "Isona i Conca Dellà",
          "ca": "Isona i Conca Dellà"
        }
      },
      {
        "code": "112",
        "names": {
          "en": "Ivars de Noguera",
          "es": "Ivars de Noguera",
          "ca": "Ivars de Noguera"
        }
      },
      {
        "code": "113",
        "names": {
          "en": "Ivars d'Urgell",
          "es": "Ivars d'Urgell",
          "ca": "Ivars d'Urgell"
        }
      },
      {
        "code": "114",
        "names": {
          "en": "Ivorra",
          "es": "Ivorra",
          "ca": "Ivorra"
        }
      },
      {
        "code": "910",
        "names": {
          "en": "Josa i Tuixén",
          "es": "Josa i Tuixén",
          "ca": "Josa i Tuixén"
        }
      },
      {
        "code": "118",
        "names": {
          "en": "Juncosa",
          "es": "Juncosa",
          "ca": "Juncosa"
        }
      },
      {
        "code": "119",
        "names": {
          "en": "Juneda",
          "es": "Juneda",
          "ca": "Juneda"
        }
      },
      {
        "code": "121",
        "names": {
          "en": "Les",
          "es": "Les",
          "ca": "Les"
        }
      },
      {
        "code": "122",
        "names": {
          "en": "Linyola",
          "es": "Linyola",
          "ca": "Linyola"
        }
      },
      {
        "code": "123",
        "names": {
          "en": "Lladorre",
          "es": "Lladorre",
          "ca": "Lladorre"
        }
      },
      {
        "code": "124",
        "names": {
          "en": "Lladurs",
          "es": "Lladurs",
          "ca": "Lladurs"
        }
      },
      {
        "code": "125",
        "names": {
          "en": "Llardecans",
          "es": "Llardecans",
          "ca": "Llardecans"
        }
      },
      {
        "code": "126",
        "names": {
          "en": "Llavorsí",
          "es": "Llavorsí",
          "ca": "Llavorsí"
        }
      },
      {
        "code": "120",
        "names": {
          "en": "Lleida",
          "es": "Lleida",
          "ca": "Lleida"
        }
      },
      {
        "code": "127",
        "names": {
          "en": "Lles de Cerdanya",
          "es": "Lles de Cerdanya",
          "ca": "Lles de Cerdanya"
        }
      },
      {
        "code": "128",
        "names": {
          "en": "Llimiana",
          "es": "Llimiana",
          "ca": "Llimiana"
        }
      },
      {
        "code": "129",
        "names": {
          "en": "Llobera",
          "es": "Llobera",
          "ca": "Llobera"
        }
      },
      {
        "code": "133",
        "names": {
          "en": "Maials",
          "es": "Maials",
          "ca": "Maials"
        }
      },
      {
        "code": "130",
        "names": {
          "en": "Maldà",
          "es": "Maldà",
          "ca": "Maldà"
        }
      },
      {
        "code": "131",
        "names": {
          "en": "Massalcoreig",
          "es": "Massalcoreig",
          "ca": "Massalcoreig"
        }
      },
      {
        "code": "132",
        "names": {
          "en": "Massoteres",
          "es": "Massoteres",
          "ca": "Massoteres"
        }
      },
      {
        "code": "134",
        "names": {
          "en": "Menàrguens",
          "es": "Menàrguens",
          "ca": "Menàrguens"
        }
      },
      {
        "code": "135",
        "names": {
          "en": "Miralcamp",
          "es": "Miralcamp",
          "ca": "Miralcamp"
        }
      },
      {
        "code": "137",
        "names": {
          "en": "Mollerussa",
          "es": "Mollerussa",
          "ca": "Mollerussa"
        }
      },
      {
        "code": "136",
        "names": {
          "en": "Molsosa, La",
          "es": "Molsosa, La",
          "ca": "Molsosa, La"
        }
      },
      {
        "code": "139",
        "names": {
          "en": "Montellà i Martinet",
          "es": "Montellà i Martinet",
          "ca": "Montellà i Martinet"
        }
      },
      {
        "code": "140",
        "names": {
          "en": "Montferrer i Castellbò",
          "es": "Montferrer i Castellbò",
          "ca": "Montferrer i Castellbò"
        }
      },
      {
        "code": "138",
        "names": {
          "en": "Montgai",
          "es": "Montgai",
          "ca": "Montgai"
        }
      },
      {
        "code": "142",
        "names": {
          "en": "Montoliu de Lleida",
          "es": "Montoliu de Lleida",
          "ca": "Montoliu de Lleida"
        }
      },
      {
        "code": "141",
        "names": {
          "en": "Montoliu de Segarra",
          "es": "Montoliu de Segarra",
          "ca": "Montoliu de Segarra"
        }
      },
      {
        "code": "143",
        "names": {
          "en": "Montornès de Segarra",
          "es": "Montornès de Segarra",
          "ca": "Montornès de Segarra"
        }
      },
      {
        "code": "145",
        "names": {
          "en": "Nalec",
          "es": "Nalec",
          "ca": "Nalec"
        }
      },
      {
        "code": "025",
        "names": {
          "en": "Naut Aran",
          "es": "Naut Aran",
          "ca": "Naut Aran"
        }
      },
      {
        "code": "146",
        "names": {
          "en": "Navès",
          "es": "Navès",
          "ca": "Navès"
        }
      },
      {
        "code": "148",
        "names": {
          "en": "Odèn",
          "es": "Odèn",
          "ca": "Odèn"
        }
      },
      {
        "code": "149",
        "names": {
          "en": "Oliana",
          "es": "Oliana",
          "ca": "Oliana"
        }
      },
      {
        "code": "150",
        "names": {
          "en": "Oliola",
          "es": "Oliola",
          "ca": "Oliola"
        }
      },
      {
        "code": "151",
        "names": {
          "en": "Olius",
          "es": "Olius",
          "ca": "Olius"
        }
      },
      {
        "code": "152",
        "names": {
          "en": "Oluges, Les",
          "es": "Oluges, Les",
          "ca": "Oluges, Les"
        }
      },
      {
        "code": "153",
        "names": {
          "en": "Omellons, Els",
          "es": "Omellons, Els",
          "ca": "Omellons, Els"
        }
      },
      {
        "code": "154",
        "names": {
          "en": "Omells de na Gaia, Els",
          "es": "Omells de na Gaia, Els",
          "ca": "Omells de na Gaia, Els"
        }
      },
      {
        "code": "155",
        "names": {
          "en": "Organyà",
          "es": "Organyà",
          "ca": "Organyà"
        }
      },
      {
        "code": "156",
        "names": {
          "en": "Os de Balaguer",
          "es": "Os de Balaguer",
          "ca": "Os de Balaguer"
        }
      },
      {
        "code": "157",
        "names": {
          "en": "Ossó de Sió",
          "es": "Ossó de Sió",
          "ca": "Ossó de Sió"
        }
      },
      {
        "code": "158",
        "names": {
          "en": "Palau d'Anglesola, El",
          "es": "Palau d'Anglesola, El",
          "ca": "Palau d'Anglesola, El"
        }
      },
      {
        "code": "164",
        "names": {
          "en": "Penelles",
          "es": "Penelles",
          "ca": "Penelles"
        }
      },
      {
        "code": "165",
        "names": {
          "en": "Peramola",
          "es": "Peramola",
          "ca": "Peramola"
        }
      },
      {
        "code": "166",
        "names": {
          "en": "Pinell de Solsonès",
          "es": "Pinell de Solsonès",
          "ca": "Pinell de Solsonès"
        }
      },
      {
        "code": "167",
        "names": {
          "en": "Pinós",
          "es": "Pinós",
          "ca": "Pinós"
        }
      },
      {
        "code": "911",
        "names": {
          "en": "Plans de Sió, Els",
          "es": "Plans de Sió, Els",
          "ca": "Plans de Sió, Els"
        }
      },
      {
        "code": "168",
        "names": {
          "en": "Poal, El",
          "es": "Poal, El",
          "ca": "Poal, El"
        }
      },
      {
        "code": "169",
        "names": {
          "en": "Pobla de Cérvoles, La",
          "es": "Pobla de Cérvoles, La",
          "ca": "Pobla de Cérvoles, La"
        }
      },
      {
        "code": "171",
        "names": {
          "en": "Pobla de Segur, La",
          "es": "Pobla de Segur, La",
          "ca": "Pobla de Segur, La"
        }
      },
      {
        "code": "030",
        "names": {
          "en": "Pont de Bar, El",
          "es": "Pont de Bar, El",
          "ca": "Pont de Bar, El"
        }
      },
      {
        "code": "173",
        "names": {
          "en": "Pont de Suert, El",
          "es": "Pont de Suert, El",
          "ca": "Pont de Suert, El"
        }
      },
      {
        "code": "172",
        "names": {
          "en": "Ponts",
          "es": "Ponts",
          "ca": "Ponts"
        }
      },
      {
        "code": "174",
        "names": {
          "en": "Portella, La",
          "es": "Portella, La",
          "ca": "Portella, La"
        }
      },
      {
        "code": "175",
        "names": {
          "en": "Prats i Sansor",
          "es": "Prats i Sansor",
          "ca": "Prats i Sansor"
        }
      },
      {
        "code": "176",
        "names": {
          "en": "Preixana",
          "es": "Preixana",
          "ca": "Preixana"
        }
      },
      {
        "code": "177",
        "names": {
          "en": "Preixens",
          "es": "Preixens",
          "ca": "Preixens"
        }
      },
      {
        "code": "179",
        "names": {
          "en": "Prullans",
          "es": "Prullans",
          "ca": "Prullans"
        }
      },
      {
        "code": "180",
        "names": {
          "en": "Puiggròs",
          "es": "Puiggròs",
          "ca": "Puiggròs"
        }
      },
      {
        "code": "181",
        "names": {
          "en": "Puigverd d'Agramunt",
          "es": "Puigverd d'Agramunt",
          "ca": "Puigverd d'Agramunt"
        }
      },
      {
        "code": "182",
        "names": {
          "en": "Puigverd de Lleida",
          "es": "Puigverd de Lleida",
          "ca": "Puigverd de Lleida"
        }
      },
      {
        "code": "183",
        "names": {
          "en": "Rialp",
          "es": "Rialp",
          "ca": "Rialp"
        }
      },
      {
        "code": "905",
        "names": {
          "en": "Ribera d'Ondara",
          "es": "Ribera d'Ondara",
          "ca": "Ribera d'Ondara"
        }
      },
      {
        "code": "185",
        "names": {
          "en": "Ribera d'Urgellet",
          "es": "Ribera d'Urgellet",
          "ca": "Ribera d'Urgellet"
        }
      },
      {
        "code": "186",
        "names": {
          "en": "Riner",
          "es": "Riner",
          "ca": "Riner"
        }
      },
      {
        "code": "913",
        "names": {
          "en": "Riu de Cerdanya",
          "es": "Riu de Cerdanya",
          "ca": "Riu de Cerdanya"
        }
      },
      {
        "code": "189",
        "names": {
          "en": "Rosselló",
          "es": "Rosselló",
          "ca": "Rosselló"
        }
      },
      {
        "code": "190",
        "names": {
          "en": "Salàs de Pallars",
          "es": "Salàs de Pallars",
          "ca": "Salàs de Pallars"
        }
      },
      {
        "code": "191",
        "names": {
          "en": "Sanaüja",
          "es": "Sanaüja",
          "ca": "Sanaüja"
        }
      },
      {
        "code": "196",
        "names": {
          "en": "Sant Esteve de la Sarga",
          "es": "Sant Esteve de la Sarga",
          "ca": "Sant Esteve de la Sarga"
        }
      },
      {
        "code": "192",
        "names": {
          "en": "Sant Guim de Freixenet",
          "es": "Sant Guim de Freixenet",
          "ca": "Sant Guim de Freixenet"
        }
      },
      {
        "code": "197",
        "names": {
          "en": "Sant Guim de la Plana",
          "es": "Sant Guim de la Plana",
          "ca": "Sant Guim de la Plana"
        }
      },
      {
        "code": "193",
        "names": {
          "en": "Sant Llorenç de Morunys",
          "es": "Sant Llorenç de Morunys",
          "ca": "Sant Llorenç de Morunys"
        }
      },
      {
        "code": "902",
        "names": {
          "en": "Sant Martí de Riucorb",
          "es": "Sant Martí de Riucorb",
          "ca": "Sant Martí de Riucorb"
        }
      },
      {
        "code": "194",
        "names": {
          "en": "Sant Ramon",
          "es": "Sant Ramon",
          "ca": "Sant Ramon"
        }
      },
      {
        "code": "201",
        "names": {
          "en": "Sarroca de Bellera",
          "es": "Sarroca de Bellera",
          "ca": "Sarroca de Bellera"
        }
      },
      {
        "code": "200",
        "names": {
          "en": "Sarroca de Lleida",
          "es": "Sarroca de Lleida",
          "ca": "Sarroca de Lleida"
        }
      },
      {
        "code": "202",
        "names": {
          "en": "Senterada",
          "es": "Senterada",
          "ca": "Senterada"
        }
      },
      {
        "code": "035",
        "names": {
          "en": "Sentiu de Sió, La",
          "es": "Sentiu de Sió, La",
          "ca": "Sentiu de Sió, La"
        }
      },
      {
        "code": "204",
        "names": {
          "en": "Seròs",
          "es": "Seròs",
          "ca": "Seròs"
        }
      },
      {
        "code": "203",
        "names": {
          "en": "Seu d'Urgell, La",
          "es": "Seu d'Urgell, La",
          "ca": "Seu d'Urgell, La"
        }
      },
      {
        "code": "205",
        "names": {
          "en": "Sidamon",
          "es": "Sidamon",
          "ca": "Sidamon"
        }
      },
      {
        "code": "206",
        "names": {
          "en": "Soleràs, El",
          "es": "Soleràs, El",
          "ca": "Soleràs, El"
        }
      },
      {
        "code": "207",
        "names": {
          "en": "Solsona",
          "es": "Solsona",
          "ca": "Solsona"
        }
      },
      {
        "code": "208",
        "names": {
          "en": "Soriguera",
          "es": "Soriguera",
          "ca": "Soriguera"
        }
      },
      {
        "code": "209",
        "names": {
          "en": "Sort",
          "es": "Sort",
          "ca": "Sort"
        }
      },
      {
        "code": "210",
        "names": {
          "en": "Soses",
          "es": "Soses",
          "ca": "Soses"
        }
      },
      {
        "code": "211",
        "names": {
          "en": "Sudanell",
          "es": "Sudanell",
          "ca": "Sudanell"
        }
      },
      {
        "code": "212",
        "names": {
          "en": "Sunyer",
          "es": "Sunyer",
          "ca": "Sunyer"
        }
      },
      {
        "code": "215",
        "names": {
          "en": "Talarn",
          "es": "Talarn",
          "ca": "Talarn"
        }
      },
      {
        "code": "216",
        "names": {
          "en": "Talavera",
          "es": "Talavera",
          "ca": "Talavera"
        }
      },
      {
        "code": "217",
        "names": {
          "en": "Tàrrega",
          "es": "Tàrrega",
          "ca": "Tàrrega"
        }
      },
      {
        "code": "218",
        "names": {
          "en": "Tarrés",
          "es": "Tarrés",
          "ca": "Tarrés"
        }
      },
      {
        "code": "219",
        "names": {
          "en": "Tarroja de Segarra",
          "es": "Tarroja de Segarra",
          "ca": "Tarroja de Segarra"
        }
      },
      {
        "code": "220",
        "names": {
          "en": "Térmens",
          "es": "Térmens",
          "ca": "Térmens"
        }
      },
      {
        "code": "221",
        "names": {
          "en": "Tírvia",
          "es": "Tírvia",
          "ca": "Tírvia"
        }
      },
      {
        "code": "222",
        "names": {
          "en": "Tiurana",
          "es": "Tiurana",
          "ca": "Tiurana"
        }
      },
      {
        "code": "223",
        "names": {
          "en": "Torà",
          "es": "Torà",
          "ca": "Torà"
        }
      },
      {
        "code": "224",
        "names": {
          "en": "Torms, Els",
          "es": "Torms, Els",
          "ca": "Torms, Els"
        }
      },
      {
        "code": "225",
        "names": {
          "en": "Tornabous",
          "es": "Tornabous",
          "ca": "Tornabous"
        }
      },
      {
        "code": "227",
        "names": {
          "en": "Torre de Cabdella, La",
          "es": "Torre de Cabdella, La",
          "ca": "Torre de Cabdella, La"
        }
      },
      {
        "code": "226",
        "names": {
          "en": "Torrebesses",
          "es": "Torrebesses",
          "ca": "Torrebesses"
        }
      },
      {
        "code": "228",
        "names": {
          "en": "Torrefarrera",
          "es": "Torrefarrera",
          "ca": "Torrefarrera"
        }
      },
      {
        "code": "907",
        "names": {
          "en": "Torrefeta i Florejacs",
          "es": "Torrefeta i Florejacs",
          "ca": "Torrefeta i Florejacs"
        }
      },
      {
        "code": "230",
        "names": {
          "en": "Torregrossa",
          "es": "Torregrossa",
          "ca": "Torregrossa"
        }
      },
      {
        "code": "231",
        "names": {
          "en": "Torrelameu",
          "es": "Torrelameu",
          "ca": "Torrelameu"
        }
      },
      {
        "code": "232",
        "names": {
          "en": "Torres de Segre",
          "es": "Torres de Segre",
          "ca": "Torres de Segre"
        }
      },
      {
        "code": "233",
        "names": {
          "en": "Torre-serona",
          "es": "Torre-serona",
          "ca": "Torre-serona"
        }
      },
      {
        "code": "234",
        "names": {
          "en": "Tremp",
          "es": "Tremp",
          "ca": "Tremp"
        }
      },
      {
        "code": "043",
        "names": {
          "en": "Vall de Boí, La",
          "es": "Vall de Boí, La",
          "ca": "Vall de Boí, La"
        }
      },
      {
        "code": "901",
        "names": {
          "en": "Vall de Cardós",
          "es": "Vall de Cardós",
          "ca": "Vall de Cardós"
        }
      },
      {
        "code": "238",
        "names": {
          "en": "Vallbona de les Monges",
          "es": "Vallbona de les Monges",
          "ca": "Vallbona de les Monges"
        }
      },
      {
        "code": "240",
        "names": {
          "en": "Vallfogona de Balaguer",
          "es": "Vallfogona de Balaguer",
          "ca": "Vallfogona de Balaguer"
        }
      },
      {
        "code": "906",
        "names": {
          "en": "Valls d'Aguilar, Les",
          "es": "Valls d'Aguilar, Les",
          "ca": "Valls d'Aguilar, Les"
        }
      },
      {
        "code": "239",
        "names": {
          "en": "Valls de Valira, Les",
          "es": "Valls de Valira, Les",
          "ca": "Valls de Valira, Les"
        }
      },
      {
        "code": "909",
        "names": {
          "en": "Vansa i Fórnols, La",
          "es": "Vansa i Fórnols, La",
          "ca": "Vansa i Fórnols, La"
        }
      },
      {
        "code": "242",
        "names": {
          "en": "Verdú",
          "es": "Verdú",
          "ca": "Verdú"
        }
      },
      {
        "code": "243",
        "names": {
          "en": "Vielha e Mijaran",
          "es": "Vielha e Mijaran",
          "ca": "Vielha e Mijaran"
        }
      },
      {
        "code": "244",
        "names": {
          "en": "Vilagrassa",
          "es": "Vilagrassa",
          "ca": "Vilagrassa"
        }
      },
      {
        "code": "245",
        "names": {
          "en": "Vilaller",
          "es": "Vilaller",
          "ca": "Vilaller"
        }
      },
      {
        "code": "247",
        "names": {
          "en": "Vilamòs",
          "es": "Vilamòs",
          "ca": "Vilamòs"
        }
      },
      {
        "code": "248",
        "names": {
          "en": "Vilanova de Bellpuig",
          "es": "Vilanova de Bellpuig",
          "ca": "Vilanova de Bellpuig"
        }
      },
      {
        "code": "254",
        "names": {
          "en": "Vilanova de la Barca",
          "es": "Vilanova de la Barca",
          "ca": "Vilanova de la Barca"
        }
      },
      {
        "code": "249",
        "names": {
          "en": "Vilanova de l'Aguda",
          "es": "Vilanova de l'Aguda",
          "ca": "Vilanova de l'Aguda"
        }
      },
      {
        "code": "250",
        "names": {
          "en": "Vilanova de Meià",
          "es": "Vilanova de Meià",
          "ca": "Vilanova de Meià"
        }
      },
      {
        "code": "251",
        "names": {
          "en": "Vilanova de Segrià",
          "es": "Vilanova de Segrià",
          "ca": "Vilanova de Segrià"
        }
      },
      {
        "code": "252",
        "names": {
          "en": "Vila-sana",
          "es": "Vila-sana",
          "ca": "Vila-sana"
        }
      },
      {
        "code": "253",
        "names": {
          "en": "Vilosell, El",
          "es": "Vilosell, El",
          "ca": "Vilosell, El"
        }
      },
      {
        "code": "255",
        "names": {
          "en": "Vinaixa",
          "es": "Vinaixa",
          "ca": "Vinaixa"
        }
      }
    ],
    "shelters": [
      {
        "id": "0",
        "name": "Casa de la Vila",
        "address": "C. Major, 13",
        "latitude": 41.48047396,
        "longitude": 0.61737839,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "21",
        "name": "Biblioteca de Rosselló",
        "address": "Av. Catalunya, 2",
        "latitude": 41.69609024,
        "longitude": 0.59594716,
        "openHours": "dl. a dv. 17:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "40",
        "name": "Biblioteca pública Germanes Güell",
        "address": "Pl. Sant Antoni, 3",
        "latitude": 41.64522881,
        "longitude": 1.13855316,
        "openHours": "09:00 - 14:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "52",
        "name": "Biblioteca-Fonoteca de l'Auditori",
        "address": "Pl.  Josep Prenafeta, s/n",
        "latitude": 41.62003237,
        "longitude": 0.62842066,
        "openHours": "dl. a dj. 10:00 - 13:30 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "56",
        "name": "Claustre Convent Sant Domènec",
        "address": "C. d'Urgell, 1",
        "latitude": 41.79399795,
        "longitude": 0.80909597,
        "openHours": "dl. a ds. 10:00 - 19:00 | dg. 10:00 - 13:00",
        "hasWater": false
      },
      {
        "id": "125",
        "name": "Casal Cívic i Comunitari Balaguer - Eixample",
        "address": "C. d'Urgell, 5",
        "latitude": 41.4088959,
        "longitude": 0.8678702,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | ds. i dg. 15:00 - 21:00 || Agost: dl. a dv. 12:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "129",
        "name": "Casal Cívic i Comunitari Ponts",
        "address": "Pl. Planell, 7",
        "latitude": 41.9154801,
        "longitude": 1.1833158,
        "openHours": "Juliol: dl. a dv. 09:00 - 13:30 i 15:00 - 21:00 | ds. 10:00 - 13:30 i 15:00 - 20:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "169",
        "name": "Centre de serveis",
        "address": "Ctra. de tarragona, 3",
        "latitude": 41.42803665,
        "longitude": 0.97648256,
        "openHours": "15:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "187",
        "name": "Complex esportiu municipal",
        "address": "Av. de l'esport, 1",
        "latitude": 41.67732713,
        "longitude": 1.2715636,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "214",
        "name": "Lo Cabildo",
        "address": "C.Sant Joan, 10",
        "latitude": 41.79369058,
        "longitude": 1.0485752,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "226",
        "name": "Piscina municipal d'Isona i Conca Dellà",
        "address": "C. de Sant Vicenç, 81, Isona",
        "latitude": 42.12146777,
        "longitude": 1.05141003,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "240",
        "name": "Ajuntament",
        "address": "C. Bassal, 4",
        "latitude": 41.87578406,
        "longitude": 1.30957784,
        "openHours": "11:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "242",
        "name": "Parc Màgic d'Almenar",
        "address": "C. Pont de l'Almúnia, 1",
        "latitude": 41.79293188,
        "longitude": 0.57391037,
        "openHours": "08:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "249",
        "name": "Casal Cívic i Comunitari Solsona",
        "address": "C. d'Antoni Gaudí, 2-A (ctda. Pg. Sant Antoni Maria Claret)",
        "latitude": 41.9943696,
        "longitude": 1.5106318,
        "openHours": "dl. a dv. 09:00 - 14:00 i 15:00 - 21:00 | ds. 16:00 - 21:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "253",
        "name": "Piscines municipals de Barruera",
        "address": "C. Del Eiu",
        "latitude": 42.502863,
        "longitude": 0.797085,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "260",
        "name": "Centre sènior Secà Sant Pere",
        "address": "Pl. Sant Pere, 3",
        "latitude": 41.63632961,
        "longitude": 0.62975604,
        "openHours": "09:30 - 12:30",
        "hasWater": true
      },
      {
        "id": "275",
        "name": "Centre cívic Balàfia",
        "address": "C. Terrassa, 1",
        "latitude": 41.62774314,
        "longitude": 0.62631271,
        "openHours": "09:30 - 13:30 i 16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "296",
        "name": "Poliesportiu",
        "address": "Pl. de l'esglesia",
        "latitude": 42.73751618,
        "longitude": 0.71966274,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "304",
        "name": "Piscina",
        "address": "Trav. Escoles, s/n",
        "latitude": 41.4293627,
        "longitude": 0.97077472,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "316",
        "name": "Piscina municipal",
        "address": "C. Calvari, s/n",
        "latitude": 41.3646193,
        "longitude": 0.9172025,
        "openHours": "11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "321",
        "name": "Llar de jubilats Sant Jordi",
        "address": "Pl. Major, 10",
        "latitude": 41.54333226,
        "longitude": 0.733484,
        "openHours": "11:00 - 13:00 i 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "326",
        "name": "Centre sènior de Bonaire",
        "address": "C. Bonaire, 37",
        "latitude": 41.61971016,
        "longitude": 0.62226939,
        "openHours": "16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "328",
        "name": "Sala polivalent de l'ajuntament",
        "address": "Ctra. de Bellpuig, 23",
        "latitude": 41.41408297,
        "longitude": 0.68286915,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "339",
        "name": "Biblioteca Salvador Espriu",
        "address": "Pl. Pau Casals",
        "latitude": 41.71080996,
        "longitude": 0.90291821,
        "openHours": "16:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "344",
        "name": "Local social Vilagrasseta (antigues Escoles)",
        "address": "C. de l'esglèsia, s/n",
        "latitude": 41.605551,
        "longitude": 1.28223,
        "openHours": "09:00 - 14:00 i 16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "349",
        "name": "Casal de gent gran",
        "address": "Pl. Major, 1",
        "latitude": 41.64825099,
        "longitude": 0.97117649,
        "openHours": "08:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "375",
        "name": "Bar Llar del poble de Montoliu de Lleida",
        "address": "C. La Creu",
        "latitude": 41.56053481,
        "longitude": 0.58842222,
        "openHours": "08:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "376",
        "name": "Centre d'Art La Panera",
        "address": "Pl. de la Panera, 2",
        "latitude": 41.61727618,
        "longitude": 0.62250939,
        "openHours": "dt. a ds. 10:00 - 14:00 i 17:00 - 19:00 | dg. i festius 11:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "378",
        "name": "Piscina",
        "address": "C. de l'Esport, s/n",
        "latitude": 42.0673848,
        "longitude": 1.3164511,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "397",
        "name": "Bar de Noves de Segre",
        "address": "C. Diputat Garriga, 3",
        "latitude": 42.29411,
        "longitude": 1.3418168,
        "openHours": "dl. a dv. 09:30 - 13:30",
        "hasWater": true
      },
      {
        "id": "403",
        "name": "Biblioteca municipal",
        "address": "Pl. de la Sardana, 3",
        "latitude": 41.69001707,
        "longitude": 0.69509288,
        "openHours": "16:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "415",
        "name": "Biblioteca Margarida de Montferrat",
        "address": "C. Miracle, 23, 2n pis",
        "latitude": 41.78838236,
        "longitude": 0.80556804,
        "openHours": "dl. 16:00 - 20:30 | dt. a dv. 09:00 - 14:00 | ds. tancat",
        "hasWater": true
      },
      {
        "id": "454",
        "name": "Centre sènior de la Bordeta",
        "address": "C. Sant Jaume, 1",
        "latitude": 41.60530085,
        "longitude": 0.64253936,
        "openHours": "09:00 - 14:00 i 18:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "471",
        "name": "Piscines municipals",
        "address": "Pg. del parc esportiu",
        "latitude": 41.64507898,
        "longitude": 1.14584428,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "486",
        "name": "MORERA, Museu d'Art Modern i Contemporani de Lleida",
        "address": "Rbla. de Ferran, 13",
        "latitude": 41.61770473,
        "longitude": 0.62959902,
        "openHours": "dt. a ds. 10:00 - 14:00 i 17:00 - 19:00 | dg. i festius 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "505",
        "name": "Casal social",
        "address": "C. Planeta, 32-34",
        "latitude": 41.42610707,
        "longitude": 0.59555573,
        "openHours": "08:00 - 00:00",
        "hasWater": false
      },
      {
        "id": "508",
        "name": "Biblioteca La Renaixença",
        "address": "Pl. Major, 7",
        "latitude": 41.54350175,
        "longitude": 0.73331283,
        "openHours": "16:15 - 20:00",
        "hasWater": true
      },
      {
        "id": "510",
        "name": "Biblioteca municipal",
        "address": "Av. Onze de Setembre, 1",
        "latitude": 41.78694816,
        "longitude": 1.28955057,
        "openHours": "dt., dj. i ds. 10:00 - 13:00 | dl. a dv. 16:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "516",
        "name": "Piscines municipals",
        "address": "C. Afores, s/n",
        "latitude": 41.55928015,
        "longitude": 0.59307303,
        "openHours": "Fins 11/08: 12:00 - 21:00 || Fins 01/09: 11:30 - 20:30",
        "hasWater": false
      },
      {
        "id": "534",
        "name": "Sala polivalent",
        "address": "C. Gaudí, 2",
        "latitude": 41.99459052,
        "longitude": 1.51365583,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "541",
        "name": "Piscina Ardèvol",
        "address": "Ctra. Torà, s/n,  25287 Ardèvol",
        "latitude": 41.85068887,
        "longitude": 1.51849395,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "552",
        "name": "Piscina municipal",
        "address": "C. de la font, 1",
        "latitude": 42.07470596,
        "longitude": 0.91718659,
        "openHours": "Matí: 11:00 - 14:00 | Tarda: 16:00 - 19:15",
        "hasWater": true
      },
      {
        "id": "561",
        "name": "Local social de Bellmunt d'Urgell",
        "address": "Pl. Escoles",
        "latitude": 41.773538,
        "longitude": 0.95345458,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "567",
        "name": "Casal Cívic i Comunitari Cervera",
        "address": "C. de Manuel Ibarra, s/n (cant. Pare Claret)",
        "latitude": 42.0150629,
        "longitude": 1.0375184,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | ds. 10:00 - 14:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "590",
        "name": "Gimnàs municipal",
        "address": "C. Creueta, s/n",
        "latitude": 42.13350028,
        "longitude": 1.5914873,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "634",
        "name": "Centre de serveis polivalent",
        "address": "Carretera, 21",
        "latitude": 41.62865999,
        "longitude": 0.83118646,
        "openHours": "11:00 -20:00",
        "hasWater": true
      },
      {
        "id": "641",
        "name": "Piscines municipals pi",
        "address": "Urb. el pi de sant just 25280",
        "latitude": 41.97218124,
        "longitude": 1.56162993,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "660",
        "name": "Pavelló Poliesportiu",
        "address": "Pg. Pau Casals, 29",
        "latitude": 41.71640434,
        "longitude": 0.76159311,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "679",
        "name": "Centre sènior de Santa Cecília",
        "address": "C. Eduardo Velasco, 5",
        "latitude": 41.61296357,
        "longitude": 0.63290668,
        "openHours": "09:30 - 13:00 i 16:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "686",
        "name": "Piscines municipals de Miralcamp",
        "address": "C. Jacint Verdaguer, s/n",
        "latitude": 41.60584188,
        "longitude": 0.87753698,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "741",
        "name": "Casal Cívic i Comunitari Tremp",
        "address": "Parc del Pinell, s/n (C. F)",
        "latitude": 42.1624336,
        "longitude": 0.893825,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | ds. i dg. 15:00 - 21:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "757",
        "name": "Centre cívic Mariola",
        "address": "C. Artur Mor, 1",
        "latitude": 41.61313546,
        "longitude": 0.61143631,
        "openHours": "dl. a dv. 09:30 - 18:00 | ds. i dg. 14:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "767",
        "name": "Sala de plens",
        "address": "Pl. Bisbe Benlloch, 1",
        "latitude": 41.78480637,
        "longitude": 1.28800181,
        "openHours": "dl. a dv. 09:00 - 14:00 | dj. 16:30 - 19:00",
        "hasWater": true
      },
      {
        "id": "788",
        "name": "Piscines municipals",
        "address": "Camí de Sunyer, s/n",
        "latitude": 41.52171764,
        "longitude": 0.61634633,
        "openHours": "10:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "793",
        "name": "Piscina municipal",
        "address": "Pl. Catalunya, s/n",
        "latitude": 41.605763,
        "longitude": 1.040316,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "819",
        "name": "Casal Cívic i Comunitari Tàrrega",
        "address": "C. de Salvador Espriu, 9",
        "latitude": 41.6430826,
        "longitude": 1.1359135,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 13:30 i 15:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "833",
        "name": "Centre sènior de Democràcia",
        "address": "C. Comerç, 38",
        "latitude": 41.6184704,
        "longitude": 0.63128043,
        "openHours": "16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "834",
        "name": "Museu de l'Aigua",
        "address": "Av. Miquel Batllori, 52",
        "latitude": 41.60374567,
        "longitude": 0.63587546,
        "openHours": "dt. a dg. 11:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "836",
        "name": "Piscines municipals d'Artesa de Segre",
        "address": "C. Camp de Futbol, 1, Artesa de Segre",
        "latitude": 41.89586851,
        "longitude": 1.0424715,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "849",
        "name": "Biblioteca pública Maria Barbal",
        "address": "Pl. de Catalunya, 6, 25620 Tremp, Lleida",
        "latitude": 42.16528446,
        "longitude": 0.89254613,
        "openHours": "Fins 21/06: Matí: dl. a dc. i ds. 10:00 - 13:30 | Tarda: dl. a dv. 16:00 - 20:00 || De 24/06 a 31/07: Matí: dl. a dv. 09:00 - 14:00 | Tarda: dl. 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "860",
        "name": "Sala polivalent bar piscines",
        "address": "C. la Bassa, s/n",
        "latitude": 41.54135985,
        "longitude": 0.73349473,
        "openHours": "07:00 - 23:00",
        "hasWater": true
      },
      {
        "id": "865",
        "name": "Parc del Reial",
        "address": "C. Pla d'Almatà",
        "latitude": 41.79686514,
        "longitude": 0.80001381,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "868",
        "name": "Cafeteria Centre cívic Pardinyes",
        "address": "C. Sant Pere Claver, 5",
        "latitude": 41.62615597,
        "longitude": 0.63799104,
        "openHours": "dl. a dv. 09:30-21:30 || Tancat del 15 al 31 d'agost",
        "hasWater": true
      },
      {
        "id": "876",
        "name": "Piscina municipal",
        "address": "Pl. portal de les Garrigues, 5",
        "latitude": 41.49428837,
        "longitude": 0.67306876,
        "openHours": "11:00 - 14:00 i 15:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "878",
        "name": "Llar de jubilats",
        "address": "Pl. Pau Casals",
        "latitude": 41.71100018,
        "longitude": 0.90272578,
        "openHours": "09:00 - 13:00 i 15:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "882",
        "name": "Casal social",
        "address": "C. del Bassal, 22, 25753 Sanaüja, Lleida",
        "latitude": 41.87544756,
        "longitude": 1.30978867,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "889",
        "name": "Sala d'exposicions de l'Ajuntament de Lleida",
        "address": "Av. Blondel, 40",
        "latitude": 41.6127874,
        "longitude": 0.62414387,
        "openHours": "dt. a dv. 17:00 - 20:00 | ds. 11:00 - 14:00 i 17:00 - 20:00 | dg. i festius 11:00 - 14:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "893",
        "name": "Sala polivalent",
        "address": "C. gafarro",
        "latitude": 41.97771991,
        "longitude": 1.5549301,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "904",
        "name": "Zona de lleure i picnic",
        "address": "C. Eral, s/n",
        "latitude": 41.61680314,
        "longitude": 0.96396066,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "924",
        "name": "Piscina municipal",
        "address": "C. Escoles, s/n",
        "latitude": 41.80538491,
        "longitude": 0.88016076,
        "openHours": "12:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "930",
        "name": "Ajuntament",
        "address": "Pl. Major, 7",
        "latitude": 41.54342577,
        "longitude": 0.73320299,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "941",
        "name": "Pavelló municipal de Linyola",
        "address": "C. Creueta",
        "latitude": 41.7103357,
        "longitude": 0.89694713,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "944",
        "name": "Piscina municipal de Figuerola d'Orcau",
        "address": "C. Estany Vell, 5, Figuerola d'Orcau",
        "latitude": 42.13251739,
        "longitude": 0.99977895,
        "openHours": "10:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "953",
        "name": "Centre de serveis El Roser",
        "address": "C. disset, s/n",
        "latitude": 41.80662528,
        "longitude": 0.88531448,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "999",
        "name": "Casal social",
        "address": "Pl. del Casal, s/n",
        "latitude": 41.45777718,
        "longitude": 0.3584095,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1026",
        "name": "Museu de la Noguera",
        "address": "Pl. dels Comptes d'Urgell, 5",
        "latitude": 41.78885985,
        "longitude": 0.80488975,
        "openHours": "dl. a ds.10:00 - 14:00 i 17:00 - 19:00 | dg. i festius 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1042",
        "name": "Local social - piscina municipal",
        "address": "Ctra. de Tuixent, 13",
        "latitude": 42.17856958,
        "longitude": 1.59085288,
        "openHours": "10:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1050",
        "name": "Poliesportiu",
        "address": "C. Joan XXIII, s/n",
        "latitude": 41.49146158,
        "longitude": 0.45956051,
        "openHours": "09:00 - 17:00",
        "hasWater": true
      },
      {
        "id": "1084",
        "name": "Piscina municipal de Tremp",
        "address": "C. D, 25620 Tremp, Lleida (PARC DEL PINELL)",
        "latitude": 42.1621613,
        "longitude": 0.89825412,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1087",
        "name": "Cafeteria Centre cívic Secà Sant Pere",
        "address": "Pl. Sant Pere, s/n",
        "latitude": 41.63605262,
        "longitude": 0.62904213,
        "openHours": "dl. a ds. 09:30 - 22:30",
        "hasWater": true
      },
      {
        "id": "1088",
        "name": "Església de Santa Maria de Balaguer",
        "address": "Pl. Cecília Comenge, 1",
        "latitude": 41.79189467,
        "longitude": 0.80428317,
        "openHours": "dt. a ds.10:00 - 13:00 i 17:00 - 19:00 | dg. i festius 10:00 - 13:00",
        "hasWater": false
      },
      {
        "id": "1104",
        "name": "Col·legi",
        "address": "Ctra. de Lleida, 41",
        "latitude": 41.4288676,
        "longitude": 0.97345898,
        "openHours": "09:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "1108",
        "name": "Piscines municipals d'Almenar",
        "address": "Av. Pirineus",
        "latitude": 41.80257898,
        "longitude": 0.57469992,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1109",
        "name": "Local social Sant Isidre De Gimenells",
        "address": "C. Parc, s/n   25112 Gimenells",
        "latitude": 41.65366757,
        "longitude": 0.38937456,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1123",
        "name": "Casal Cívic i Comunitari Lleida",
        "address": "C. de la Mercè, 1",
        "latitude": 41.6138154,
        "longitude": 0.6086086,
        "openHours": "dl. a dv. 09:00 - 13:30 i 15:00 - 21:00 | ds. (l'espai gent gran) 09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1142",
        "name": "Àrea recreativa del Codó",
        "address": "Creu del Codó",
        "latitude": 42.13567394,
        "longitude": 1.55710237,
        "openHours": "10:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "1150",
        "name": "Piscines municipals de Solsona",
        "address": "C. Salvador Espriu, 8",
        "latitude": 41.98904127,
        "longitude": 1.51776882,
        "openHours": "09:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1152",
        "name": "Piscina de Foradada",
        "address": "C. Afores, s/n",
        "latitude": 41.87612959,
        "longitude": 1.01082501,
        "openHours": "12:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1164",
        "name": "Casal gent gran",
        "address": "Pl. Catalunya, 1",
        "latitude": 41.60627629,
        "longitude": 1.03882822,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1172",
        "name": "Piscines municipals",
        "address": "Piscines Peramola",
        "latitude": 42.05858445,
        "longitude": 1.26672465,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1173",
        "name": "Piscines municipals",
        "address": "Ctra. Diputació, s/n",
        "latitude": 41.6429494,
        "longitude": 0.9698684,
        "openHours": "12:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1205",
        "name": "Llar de Magraners",
        "address": "Pl. Joan XXIII, 1",
        "latitude": 41.60983781,
        "longitude": 0.66253868,
        "openHours": "10:00 - 12:00 i 16:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "1214",
        "name": "Biblioteca municipal Ramon Berenguer IV",
        "address": "C. Espadós, 2",
        "latitude": 41.79701906,
        "longitude": 0.56837529,
        "openHours": "10:00 - 13:00 i 16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1222",
        "name": "Llar de Sucs",
        "address": "C. del Bou, 2",
        "latitude": 41.70218156,
        "longitude": 0.41150841,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1238",
        "name": "Llar de jubilats de Miralcamp",
        "address": "Av. Països Catalans, 1",
        "latitude": 41.60607275,
        "longitude": 0.87971558,
        "openHours": "08:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1251",
        "name": "Centre cívic Pl. Ereta",
        "address": "Pl. Ereta, 10",
        "latitude": 41.61519604,
        "longitude": 0.62289511,
        "openHours": "dl. a dv. 09:30 - 14:30",
        "hasWater": true
      },
      {
        "id": "1254",
        "name": "Piscines municipals de Maials",
        "address": "C. Barceloneta, s/n",
        "latitude": 41.36404758,
        "longitude": 0.50992985,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1263",
        "name": "Edifici cultural",
        "address": "Av. de Maria Anzizu, 30, Artesa de Segre",
        "latitude": 41.89613372,
        "longitude": 1.04542603,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1289",
        "name": "Jardins del Sant Crist",
        "address": "C. Pla d'Almatà",
        "latitude": 41.79541416,
        "longitude": 0.80558808,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1291",
        "name": "Piscines municipals",
        "address": "C. Catalunya, 45, 25337 Bellcaire d'Urgell",
        "latitude": 41.75733474,
        "longitude": 0.90437059,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1298",
        "name": "Piscines municipals",
        "address": "C. eral, s/n",
        "latitude": 41.61720159,
        "longitude": 0.96390413,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1345",
        "name": "Museu de l'Automoció Roda Roda",
        "address": "C. Santa Cecília, 22 (davant dels Camps Elisis)",
        "latitude": 41.61350172,
        "longitude": 0.63279926,
        "openHours": "dt. a ds. 11:00 - 14:00 i 17:00 - 20:00 | dg. i festius 11:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "1362",
        "name": "Ajuntament",
        "address": "Pl. de la vila, 2",
        "latitude": 41.42821988,
        "longitude": 0.97511854,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1366",
        "name": "Casal Cívic i Comunitari la Pobla de Segur",
        "address": "C. de Sant Miquel del Pui, 64",
        "latitude": 42.2505339,
        "longitude": 0.9639951,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | ds. i dg. 16:00 - 21:00 || Agost: dl. a dv. 12:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1385",
        "name": "Recinte de les piscines municipals",
        "address": "Camí del Vall",
        "latitude": 41.91245568,
        "longitude": 0.96162867,
        "openHours": "10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1404",
        "name": "Casal municipal",
        "address": "C. Farraginals, 1",
        "latitude": 41.66625571,
        "longitude": 0.55776138,
        "openHours": "09:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "1413",
        "name": "Centre cívic",
        "address": "C. de Balaguer, 5, 25138 Torrelameu, Lleida",
        "latitude": 41.70444964,
        "longitude": 0.70355115,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1415",
        "name": "Centre sènior Santa Teresina",
        "address": "C. Pica d'Estats, 4",
        "latitude": 41.61688621,
        "longitude": 0.61519268,
        "openHours": "09:30 - 13:00 i 16:30 - 20:00",
        "hasWater": true
      },
      {
        "id": "1419",
        "name": "Piscines municipals",
        "address": "Zona esportiva",
        "latitude": 41.48065251,
        "longitude": 0.61889805,
        "openHours": "11:30 - 20:30",
        "hasWater": true
      },
      {
        "id": "1427",
        "name": "Casa dels Gegants",
        "address": "Av. Blondel, 64",
        "latitude": 41.61278576,
        "longitude": 0.6241373,
        "openHours": "dt. a dv. 10:00 - 14:00 i 17:00  - 20:00 | ds. 11:00 - 13:30 i 17:00 - 20:00 | dg. i festius 11:00 - 13:30",
        "hasWater": false
      },
      {
        "id": "1449",
        "name": "Casal Cívic i Comunitari les Borges Blanques",
        "address": "C. de Màrius Torres, 3",
        "latitude": 41.5184596,
        "longitude": 0.8523082,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1502",
        "name": "piscina",
        "address": "Av. Generalitat",
        "latitude": 41.62754751,
        "longitude": 0.83174562,
        "openHours": "12:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1514",
        "name": "Piscina municipal de Balaguer",
        "address": "C. d'Urgell, 96",
        "latitude": 41.78994361,
        "longitude": 0.8176104,
        "openHours": "12:00 - 20:30",
        "hasWater": true
      },
      {
        "id": "1522",
        "name": "Centre sènior de Pardinyes",
        "address": "C. Sant Pere Claver, 1",
        "latitude": 41.62640923,
        "longitude": 0.63798576,
        "openHours": "09:30 - 12:30",
        "hasWater": true
      },
      {
        "id": "1532",
        "name": "Local social d'Ivorra",
        "address": "Pl. Major, 1, Ivorra",
        "latitude": 41.7719106,
        "longitude": 1.39630801,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1561",
        "name": "Casal Cívic i Comunitari Sort",
        "address": "C. del Doctor Carles Pol i Aleu, 8",
        "latitude": 42.4128182,
        "longitude": 1.1291667,
        "openHours": "Juliol: dl. a dv. 09:00 - 14:00 i 15:00 - 21:00 | ds. 16:00 - 21:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1564",
        "name": "Consultori",
        "address": "Pl. Major",
        "latitude": 41.91210044,
        "longitude": 0.9609584,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1578",
        "name": "La Bultra de les Franqueses",
        "address": "Marge dret del riu Segre (entre Balaguer i el Monestir Cistercenc de les Franqueses)",
        "latitude": 41.75629,
        "longitude": 0.79704,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1590",
        "name": "Cafeteria Centre cívic Balàfia",
        "address": "C. Terrassa, 1",
        "latitude": 41.62795883,
        "longitude": 0.62631271,
        "openHours": "09:30 - 13:30 i 16:30 - 19:30",
        "hasWater": true
      },
      {
        "id": "1607",
        "name": "Punt jove",
        "address": "C. de l'Esport, s/n",
        "latitude": 42.0670664,
        "longitude": 1.31629434,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1609",
        "name": "Sala d'actes de Montferrer",
        "address": "C. la Coma, 4",
        "latitude": 42.34625194,
        "longitude": 1.42426916,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1611",
        "name": "Casal Cívic i Comunitari Balaguer - El Miracle",
        "address": "C. del Miracle, 23 (cant. Germà Peralba)",
        "latitude": 41.7883262,
        "longitude": 0.803015,
        "openHours": "dl. a dv. 09:00 - 14:00 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1616",
        "name": "Piscina municipal",
        "address": "Pg. Montesquiu, 25268 Vallbona de les Monges, Lleida",
        "latitude": 41.53906854,
        "longitude": 1.08800114,
        "openHours": "11:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "1622",
        "name": "Biblioteca Carles Morató",
        "address": "Pl. de Ramon Llumà, 1",
        "latitude": 41.99499313,
        "longitude": 1.51714903,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1653",
        "name": "Casal Cívic i Comunitari la Seu d'Urgell",
        "address": "Av. de Joan Garriga i Massó, 22-26 baixos",
        "latitude": 42.3596704,
        "longitude": 1.454723,
        "openHours": "dl. a dv. 09:00 - 14:00 i 15:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "1667",
        "name": "Centre sènior de la Mariola",
        "address": "C. Artur Mor, 1",
        "latitude": 41.61635999,
        "longitude": 0.61096425,
        "openHours": "09:00  - 13:00",
        "hasWater": true
      },
      {
        "id": "1670",
        "name": "Casal d'avis",
        "address": "Pl. de la Vila, s/n",
        "latitude": 41.69059645,
        "longitude": 0.69279113,
        "openHours": "08:00 - 12:00 i 16:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1679",
        "name": "Piscines municipals de Gimenells",
        "address": "C. Parc, s/n, 25112 Gimenells",
        "latitude": 41.65398589,
        "longitude": 0.38856701,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1699",
        "name": "Biblioteca municipal de Pardinyes",
        "address": "C. Sant Pere Claver, 1",
        "latitude": 41.62644752,
        "longitude": 0.63797426,
        "openHours": "dl. 16:00 - 19:00 | dt. a dv. 10:00 - 14:00 || Agost tancat",
        "hasWater": false
      },
      {
        "id": "1708",
        "name": "Biblioteca Glòria Tudela",
        "address": "C. Doctor Gassol, 1",
        "latitude": 41.61480514,
        "longitude": 0.96110322,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1731",
        "name": "Centre cultural Sant Joan",
        "address": "Pl. Esglèsia, 1",
        "latitude": 41.71896834,
        "longitude": 0.7588261,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1741",
        "name": "Pavelló municipal per a usos socioculturals",
        "address": "C. Església, s/n",
        "latitude": 41.69012,
        "longitude": 0.72882,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1747",
        "name": "Piscina municipal",
        "address": "C. Únic, s/n",
        "latitude": 42.64473386,
        "longitude": 1.25693057,
        "openHours": "11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1748",
        "name": "Centre sènior el Pilar",
        "address": "C. Tamarit de Llitera, 6",
        "latitude": 41.62291793,
        "longitude": 0.61852094,
        "openHours": "17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1755",
        "name": "Biblioteca",
        "address": "Pl. Major, 1-CP, 25337 Bellcaire d'Urgell",
        "latitude": 41.75965262,
        "longitude": 0.90603535,
        "openHours": "09:00 - 13:00 i 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1782",
        "name": "Local social/cultural",
        "address": "Casa Nova de Valls, s/n",
        "latitude": 42.13258039,
        "longitude": 1.66729587,
        "openHours": "Indefinit",
        "hasWater": true
      }
    ]
  },
  {
    "code": "43",
    "names": {
      "en": "Tarragona",
      "es": "Tarragona",
      "ca": "Tarragona"
    },
    "cities": [
      {
        "code": "001",
        "names": {
          "en": "Aiguamúrcia",
          "es": "Aiguamúrcia",
          "ca": "Aiguamúrcia"
        }
      },
      {
        "code": "002",
        "names": {
          "en": "Albinyana",
          "es": "Albinyana",
          "ca": "Albinyana"
        }
      },
      {
        "code": "003",
        "names": {
          "en": "Albiol, L'",
          "es": "Albiol, L'",
          "ca": "Albiol, L'"
        }
      },
      {
        "code": "004",
        "names": {
          "en": "Alcanar",
          "es": "Alcanar",
          "ca": "Alcanar"
        }
      },
      {
        "code": "005",
        "names": {
          "en": "Alcover",
          "es": "Alcover",
          "ca": "Alcover"
        }
      },
      {
        "code": "904",
        "names": {
          "en": "Aldea, L'",
          "es": "Aldea, L'",
          "ca": "Aldea, L'"
        }
      },
      {
        "code": "006",
        "names": {
          "en": "Aldover",
          "es": "Aldover",
          "ca": "Aldover"
        }
      },
      {
        "code": "007",
        "names": {
          "en": "Aleixar, L'",
          "es": "Aleixar, L'",
          "ca": "Aleixar, L'"
        }
      },
      {
        "code": "008",
        "names": {
          "en": "Alfara de Carles",
          "es": "Alfara de Carles",
          "ca": "Alfara de Carles"
        }
      },
      {
        "code": "009",
        "names": {
          "en": "Alforja",
          "es": "Alforja",
          "ca": "Alforja"
        }
      },
      {
        "code": "010",
        "names": {
          "en": "Alió",
          "es": "Alió",
          "ca": "Alió"
        }
      },
      {
        "code": "011",
        "names": {
          "en": "Almoster",
          "es": "Almoster",
          "ca": "Almoster"
        }
      },
      {
        "code": "012",
        "names": {
          "en": "Altafulla",
          "es": "Altafulla",
          "ca": "Altafulla"
        }
      },
      {
        "code": "013",
        "names": {
          "en": "Ametlla de Mar, L'",
          "es": "Ametlla de Mar, L'",
          "ca": "Ametlla de Mar, L'"
        }
      },
      {
        "code": "906",
        "names": {
          "en": "Ampolla, L'",
          "es": "Ampolla, L'",
          "ca": "Ampolla, L'"
        }
      },
      {
        "code": "014",
        "names": {
          "en": "Amposta",
          "es": "Amposta",
          "ca": "Amposta"
        }
      },
      {
        "code": "016",
        "names": {
          "en": "Arboç, L'",
          "es": "Arboç, L'",
          "ca": "Arboç, L'"
        }
      },
      {
        "code": "015",
        "names": {
          "en": "Arbolí",
          "es": "Arbolí",
          "ca": "Arbolí"
        }
      },
      {
        "code": "017",
        "names": {
          "en": "Argentera, L'",
          "es": "Argentera, L'",
          "ca": "Argentera, L'"
        }
      },
      {
        "code": "018",
        "names": {
          "en": "Arnes",
          "es": "Arnes",
          "ca": "Arnes"
        }
      },
      {
        "code": "019",
        "names": {
          "en": "Ascó",
          "es": "Ascó",
          "ca": "Ascó"
        }
      },
      {
        "code": "020",
        "names": {
          "en": "Banyeres del Penedès",
          "es": "Banyeres del Penedès",
          "ca": "Banyeres del Penedès"
        }
      },
      {
        "code": "021",
        "names": {
          "en": "Barberà de la Conca",
          "es": "Barberà de la Conca",
          "ca": "Barberà de la Conca"
        }
      },
      {
        "code": "022",
        "names": {
          "en": "Batea",
          "es": "Batea",
          "ca": "Batea"
        }
      },
      {
        "code": "023",
        "names": {
          "en": "Bellmunt del Priorat",
          "es": "Bellmunt del Priorat",
          "ca": "Bellmunt del Priorat"
        }
      },
      {
        "code": "024",
        "names": {
          "en": "Bellvei",
          "es": "Bellvei",
          "ca": "Bellvei"
        }
      },
      {
        "code": "025",
        "names": {
          "en": "Benifallet",
          "es": "Benifallet",
          "ca": "Benifallet"
        }
      },
      {
        "code": "026",
        "names": {
          "en": "Benissanet",
          "es": "Benissanet",
          "ca": "Benissanet"
        }
      },
      {
        "code": "027",
        "names": {
          "en": "Bisbal de Montsant, La",
          "es": "Bisbal de Montsant, La",
          "ca": "Bisbal de Montsant, La"
        }
      },
      {
        "code": "028",
        "names": {
          "en": "Bisbal del Penedès, La",
          "es": "Bisbal del Penedès, La",
          "ca": "Bisbal del Penedès, La"
        }
      },
      {
        "code": "029",
        "names": {
          "en": "Blancafort",
          "es": "Blancafort",
          "ca": "Blancafort"
        }
      },
      {
        "code": "030",
        "names": {
          "en": "Bonastre",
          "es": "Bonastre",
          "ca": "Bonastre"
        }
      },
      {
        "code": "031",
        "names": {
          "en": "Borges del Camp, Les",
          "es": "Borges del Camp, Les",
          "ca": "Borges del Camp, Les"
        }
      },
      {
        "code": "032",
        "names": {
          "en": "Bot",
          "es": "Bot",
          "ca": "Bot"
        }
      },
      {
        "code": "033",
        "names": {
          "en": "Botarell",
          "es": "Botarell",
          "ca": "Botarell"
        }
      },
      {
        "code": "034",
        "names": {
          "en": "Bràfim",
          "es": "Bràfim",
          "ca": "Bràfim"
        }
      },
      {
        "code": "035",
        "names": {
          "en": "Cabacés",
          "es": "Cabacés",
          "ca": "Cabacés"
        }
      },
      {
        "code": "036",
        "names": {
          "en": "Cabra del Camp",
          "es": "Cabra del Camp",
          "ca": "Cabra del Camp"
        }
      },
      {
        "code": "037",
        "names": {
          "en": "Calafell",
          "es": "Calafell",
          "ca": "Calafell"
        }
      },
      {
        "code": "903",
        "names": {
          "en": "Camarles",
          "es": "Camarles",
          "ca": "Camarles"
        }
      },
      {
        "code": "038",
        "names": {
          "en": "Cambrils",
          "es": "Cambrils",
          "ca": "Cambrils"
        }
      },
      {
        "code": "907",
        "names": {
          "en": "Canonja, La",
          "es": "Canonja, La",
          "ca": "Canonja, La"
        }
      },
      {
        "code": "039",
        "names": {
          "en": "Capafonts",
          "es": "Capafonts",
          "ca": "Capafonts"
        }
      },
      {
        "code": "040",
        "names": {
          "en": "Capçanes",
          "es": "Capçanes",
          "ca": "Capçanes"
        }
      },
      {
        "code": "041",
        "names": {
          "en": "Caseres",
          "es": "Caseres",
          "ca": "Caseres"
        }
      },
      {
        "code": "042",
        "names": {
          "en": "Castellvell del Camp",
          "es": "Castellvell del Camp",
          "ca": "Castellvell del Camp"
        }
      },
      {
        "code": "043",
        "names": {
          "en": "Catllar, El",
          "es": "Catllar, El",
          "ca": "Catllar, El"
        }
      },
      {
        "code": "045",
        "names": {
          "en": "Colldejou",
          "es": "Colldejou",
          "ca": "Colldejou"
        }
      },
      {
        "code": "046",
        "names": {
          "en": "Conesa",
          "es": "Conesa",
          "ca": "Conesa"
        }
      },
      {
        "code": "047",
        "names": {
          "en": "Constantí",
          "es": "Constantí",
          "ca": "Constantí"
        }
      },
      {
        "code": "048",
        "names": {
          "en": "Corbera d'Ebre",
          "es": "Corbera d'Ebre",
          "ca": "Corbera d'Ebre"
        }
      },
      {
        "code": "049",
        "names": {
          "en": "Cornudella de Montsant",
          "es": "Cornudella de Montsant",
          "ca": "Cornudella de Montsant"
        }
      },
      {
        "code": "050",
        "names": {
          "en": "Creixell",
          "es": "Creixell",
          "ca": "Creixell"
        }
      },
      {
        "code": "051",
        "names": {
          "en": "Cunit",
          "es": "Cunit",
          "ca": "Cunit"
        }
      },
      {
        "code": "901",
        "names": {
          "en": "Deltebre",
          "es": "Deltebre",
          "ca": "Deltebre"
        }
      },
      {
        "code": "053",
        "names": {
          "en": "Duesaigües",
          "es": "Duesaigües",
          "ca": "Duesaigües"
        }
      },
      {
        "code": "054",
        "names": {
          "en": "Espluga de Francolí, L'",
          "es": "Espluga de Francolí, L'",
          "ca": "Espluga de Francolí, L'"
        }
      },
      {
        "code": "055",
        "names": {
          "en": "Falset",
          "es": "Falset",
          "ca": "Falset"
        }
      },
      {
        "code": "056",
        "names": {
          "en": "Fatarella, La",
          "es": "Fatarella, La",
          "ca": "Fatarella, La"
        }
      },
      {
        "code": "057",
        "names": {
          "en": "Febró, La",
          "es": "Febró, La",
          "ca": "Febró, La"
        }
      },
      {
        "code": "058",
        "names": {
          "en": "Figuera, La",
          "es": "Figuera, La",
          "ca": "Figuera, La"
        }
      },
      {
        "code": "059",
        "names": {
          "en": "Figuerola del Camp",
          "es": "Figuerola del Camp",
          "ca": "Figuerola del Camp"
        }
      },
      {
        "code": "060",
        "names": {
          "en": "Flix",
          "es": "Flix",
          "ca": "Flix"
        }
      },
      {
        "code": "061",
        "names": {
          "en": "Forès",
          "es": "Forès",
          "ca": "Forès"
        }
      },
      {
        "code": "062",
        "names": {
          "en": "Freginals",
          "es": "Freginals",
          "ca": "Freginals"
        }
      },
      {
        "code": "063",
        "names": {
          "en": "Galera, La",
          "es": "Galera, La",
          "ca": "Galera, La"
        }
      },
      {
        "code": "064",
        "names": {
          "en": "Gandesa",
          "es": "Gandesa",
          "ca": "Gandesa"
        }
      },
      {
        "code": "065",
        "names": {
          "en": "Garcia",
          "es": "Garcia",
          "ca": "Garcia"
        }
      },
      {
        "code": "066",
        "names": {
          "en": "Garidells, Els",
          "es": "Garidells, Els",
          "ca": "Garidells, Els"
        }
      },
      {
        "code": "067",
        "names": {
          "en": "Ginestar",
          "es": "Ginestar",
          "ca": "Ginestar"
        }
      },
      {
        "code": "068",
        "names": {
          "en": "Godall",
          "es": "Godall",
          "ca": "Godall"
        }
      },
      {
        "code": "069",
        "names": {
          "en": "Gratallops",
          "es": "Gratallops",
          "ca": "Gratallops"
        }
      },
      {
        "code": "070",
        "names": {
          "en": "Guiamets, Els",
          "es": "Guiamets, Els",
          "ca": "Guiamets, Els"
        }
      },
      {
        "code": "071",
        "names": {
          "en": "Horta de Sant Joan",
          "es": "Horta de Sant Joan",
          "ca": "Horta de Sant Joan"
        }
      },
      {
        "code": "072",
        "names": {
          "en": "Lloar, El",
          "es": "Lloar, El",
          "ca": "Lloar, El"
        }
      },
      {
        "code": "073",
        "names": {
          "en": "Llorac",
          "es": "Llorac",
          "ca": "Llorac"
        }
      },
      {
        "code": "074",
        "names": {
          "en": "Llorenç del Penedès",
          "es": "Llorenç del Penedès",
          "ca": "Llorenç del Penedès"
        }
      },
      {
        "code": "076",
        "names": {
          "en": "Marçà",
          "es": "Marçà",
          "ca": "Marçà"
        }
      },
      {
        "code": "075",
        "names": {
          "en": "Margalef",
          "es": "Margalef",
          "ca": "Margalef"
        }
      },
      {
        "code": "077",
        "names": {
          "en": "Mas de Barberans",
          "es": "Mas de Barberans",
          "ca": "Mas de Barberans"
        }
      },
      {
        "code": "078",
        "names": {
          "en": "Masdenverge",
          "es": "Masdenverge",
          "ca": "Masdenverge"
        }
      },
      {
        "code": "079",
        "names": {
          "en": "Masllorenç",
          "es": "Masllorenç",
          "ca": "Masllorenç"
        }
      },
      {
        "code": "080",
        "names": {
          "en": "Masó, La",
          "es": "Masó, La",
          "ca": "Masó, La"
        }
      },
      {
        "code": "081",
        "names": {
          "en": "Maspujols",
          "es": "Maspujols",
          "ca": "Maspujols"
        }
      },
      {
        "code": "082",
        "names": {
          "en": "Masroig, El",
          "es": "Masroig, El",
          "ca": "Masroig, El"
        }
      },
      {
        "code": "083",
        "names": {
          "en": "Milà, El",
          "es": "Milà, El",
          "ca": "Milà, El"
        }
      },
      {
        "code": "084",
        "names": {
          "en": "Miravet",
          "es": "Miravet",
          "ca": "Miravet"
        }
      },
      {
        "code": "085",
        "names": {
          "en": "Molar, El",
          "es": "Molar, El",
          "ca": "Molar, El"
        }
      },
      {
        "code": "086",
        "names": {
          "en": "Montblanc",
          "es": "Montblanc",
          "ca": "Montblanc"
        }
      },
      {
        "code": "088",
        "names": {
          "en": "Montbrió del Camp",
          "es": "Montbrió del Camp",
          "ca": "Montbrió del Camp"
        }
      },
      {
        "code": "089",
        "names": {
          "en": "Montferri",
          "es": "Montferri",
          "ca": "Montferri"
        }
      },
      {
        "code": "090",
        "names": {
          "en": "Montmell, El",
          "es": "Montmell, El",
          "ca": "Montmell, El"
        }
      },
      {
        "code": "091",
        "names": {
          "en": "Mont-ral",
          "es": "Mont-ral",
          "ca": "Mont-ral"
        }
      },
      {
        "code": "092",
        "names": {
          "en": "Mont-roig del Camp",
          "es": "Mont-roig del Camp",
          "ca": "Mont-roig del Camp"
        }
      },
      {
        "code": "093",
        "names": {
          "en": "Móra d'Ebre",
          "es": "Móra d'Ebre",
          "ca": "Móra d'Ebre"
        }
      },
      {
        "code": "094",
        "names": {
          "en": "Móra la Nova",
          "es": "Móra la Nova",
          "ca": "Móra la Nova"
        }
      },
      {
        "code": "095",
        "names": {
          "en": "Morell, El",
          "es": "Morell, El",
          "ca": "Morell, El"
        }
      },
      {
        "code": "096",
        "names": {
          "en": "Morera de Montsant, La",
          "es": "Morera de Montsant, La",
          "ca": "Morera de Montsant, La"
        }
      },
      {
        "code": "097",
        "names": {
          "en": "Nou de Gaià, La",
          "es": "Nou de Gaià, La",
          "ca": "Nou de Gaià, La"
        }
      },
      {
        "code": "098",
        "names": {
          "en": "Nulles",
          "es": "Nulles",
          "ca": "Nulles"
        }
      },
      {
        "code": "100",
        "names": {
          "en": "Pallaresos, Els",
          "es": "Pallaresos, Els",
          "ca": "Pallaresos, Els"
        }
      },
      {
        "code": "099",
        "names": {
          "en": "Palma d'Ebre, La",
          "es": "Palma d'Ebre, La",
          "ca": "Palma d'Ebre, La"
        }
      },
      {
        "code": "101",
        "names": {
          "en": "Passanant i Belltall",
          "es": "Passanant i Belltall",
          "ca": "Passanant i Belltall"
        }
      },
      {
        "code": "102",
        "names": {
          "en": "Paüls",
          "es": "Paüls",
          "ca": "Paüls"
        }
      },
      {
        "code": "103",
        "names": {
          "en": "Perafort",
          "es": "Perafort",
          "ca": "Perafort"
        }
      },
      {
        "code": "104",
        "names": {
          "en": "Perelló, El",
          "es": "Perelló, El",
          "ca": "Perelló, El"
        }
      },
      {
        "code": "105",
        "names": {
          "en": "Piles, Les",
          "es": "Piles, Les",
          "ca": "Piles, Les"
        }
      },
      {
        "code": "106",
        "names": {
          "en": "Pinell de Brai, El",
          "es": "Pinell de Brai, El",
          "ca": "Pinell de Brai, El"
        }
      },
      {
        "code": "107",
        "names": {
          "en": "Pira",
          "es": "Pira",
          "ca": "Pira"
        }
      },
      {
        "code": "108",
        "names": {
          "en": "Pla de Santa Maria, El",
          "es": "Pla de Santa Maria, El",
          "ca": "Pla de Santa Maria, El"
        }
      },
      {
        "code": "109",
        "names": {
          "en": "Pobla de Mafumet, La",
          "es": "Pobla de Mafumet, La",
          "ca": "Pobla de Mafumet, La"
        }
      },
      {
        "code": "110",
        "names": {
          "en": "Pobla de Massaluca, La",
          "es": "Pobla de Massaluca, La",
          "ca": "Pobla de Massaluca, La"
        }
      },
      {
        "code": "111",
        "names": {
          "en": "Pobla de Montornès, La",
          "es": "Pobla de Montornès, La",
          "ca": "Pobla de Montornès, La"
        }
      },
      {
        "code": "112",
        "names": {
          "en": "Poboleda",
          "es": "Poboleda",
          "ca": "Poboleda"
        }
      },
      {
        "code": "113",
        "names": {
          "en": "Pont d'Armentera, El",
          "es": "Pont d'Armentera, El",
          "ca": "Pont d'Armentera, El"
        }
      },
      {
        "code": "141",
        "names": {
          "en": "Pontils",
          "es": "Pontils",
          "ca": "Pontils"
        }
      },
      {
        "code": "114",
        "names": {
          "en": "Porrera",
          "es": "Porrera",
          "ca": "Porrera"
        }
      },
      {
        "code": "115",
        "names": {
          "en": "Pradell de la Teixeta",
          "es": "Pradell de la Teixeta",
          "ca": "Pradell de la Teixeta"
        }
      },
      {
        "code": "116",
        "names": {
          "en": "Prades",
          "es": "Prades",
          "ca": "Prades"
        }
      },
      {
        "code": "117",
        "names": {
          "en": "Prat de Comte",
          "es": "Prat de Comte",
          "ca": "Prat de Comte"
        }
      },
      {
        "code": "118",
        "names": {
          "en": "Pratdip",
          "es": "Pratdip",
          "ca": "Pratdip"
        }
      },
      {
        "code": "119",
        "names": {
          "en": "Puigpelat",
          "es": "Puigpelat",
          "ca": "Puigpelat"
        }
      },
      {
        "code": "120",
        "names": {
          "en": "Querol",
          "es": "Querol",
          "ca": "Querol"
        }
      },
      {
        "code": "136",
        "names": {
          "en": "Ràpita, La",
          "es": "Ràpita, La",
          "ca": "Ràpita, La"
        }
      },
      {
        "code": "121",
        "names": {
          "en": "Rasquera",
          "es": "Rasquera",
          "ca": "Rasquera"
        }
      },
      {
        "code": "122",
        "names": {
          "en": "Renau",
          "es": "Renau",
          "ca": "Renau"
        }
      },
      {
        "code": "123",
        "names": {
          "en": "Reus",
          "es": "Reus",
          "ca": "Reus"
        }
      },
      {
        "code": "124",
        "names": {
          "en": "Riba, La",
          "es": "Riba, La",
          "ca": "Riba, La"
        }
      },
      {
        "code": "125",
        "names": {
          "en": "Riba-roja d'Ebre",
          "es": "Riba-roja d'Ebre",
          "ca": "Riba-roja d'Ebre"
        }
      },
      {
        "code": "126",
        "names": {
          "en": "Riera de Gaià, La",
          "es": "Riera de Gaià, La",
          "ca": "Riera de Gaià, La"
        }
      },
      {
        "code": "127",
        "names": {
          "en": "Riudecanyes",
          "es": "Riudecanyes",
          "ca": "Riudecanyes"
        }
      },
      {
        "code": "128",
        "names": {
          "en": "Riudecols",
          "es": "Riudecols",
          "ca": "Riudecols"
        }
      },
      {
        "code": "129",
        "names": {
          "en": "Riudoms",
          "es": "Riudoms",
          "ca": "Riudoms"
        }
      },
      {
        "code": "130",
        "names": {
          "en": "Rocafort de Queralt",
          "es": "Rocafort de Queralt",
          "ca": "Rocafort de Queralt"
        }
      },
      {
        "code": "131",
        "names": {
          "en": "Roda de Berà",
          "es": "Roda de Berà",
          "ca": "Roda de Berà"
        }
      },
      {
        "code": "132",
        "names": {
          "en": "Rodonyà",
          "es": "Rodonyà",
          "ca": "Rodonyà"
        }
      },
      {
        "code": "133",
        "names": {
          "en": "Roquetes",
          "es": "Roquetes",
          "ca": "Roquetes"
        }
      },
      {
        "code": "134",
        "names": {
          "en": "Rourell, El",
          "es": "Rourell, El",
          "ca": "Rourell, El"
        }
      },
      {
        "code": "135",
        "names": {
          "en": "Salomó",
          "es": "Salomó",
          "ca": "Salomó"
        }
      },
      {
        "code": "905",
        "names": {
          "en": "Salou",
          "es": "Salou",
          "ca": "Salou"
        }
      },
      {
        "code": "137",
        "names": {
          "en": "Sant Jaume dels Domenys",
          "es": "Sant Jaume dels Domenys",
          "ca": "Sant Jaume dels Domenys"
        }
      },
      {
        "code": "902",
        "names": {
          "en": "Sant Jaume d'Enveja",
          "es": "Sant Jaume d'Enveja",
          "ca": "Sant Jaume d'Enveja"
        }
      },
      {
        "code": "138",
        "names": {
          "en": "Santa Bàrbara",
          "es": "Santa Bàrbara",
          "ca": "Santa Bàrbara"
        }
      },
      {
        "code": "139",
        "names": {
          "en": "Santa Coloma de Queralt",
          "es": "Santa Coloma de Queralt",
          "ca": "Santa Coloma de Queralt"
        }
      },
      {
        "code": "140",
        "names": {
          "en": "Santa Oliva",
          "es": "Santa Oliva",
          "ca": "Santa Oliva"
        }
      },
      {
        "code": "142",
        "names": {
          "en": "Sarral",
          "es": "Sarral",
          "ca": "Sarral"
        }
      },
      {
        "code": "143",
        "names": {
          "en": "Savallà del Comtat",
          "es": "Savallà del Comtat",
          "ca": "Savallà del Comtat"
        }
      },
      {
        "code": "144",
        "names": {
          "en": "Secuita, La",
          "es": "Secuita, La",
          "ca": "Secuita, La"
        }
      },
      {
        "code": "145",
        "names": {
          "en": "Selva del Camp, La",
          "es": "Selva del Camp, La",
          "ca": "Selva del Camp, La"
        }
      },
      {
        "code": "146",
        "names": {
          "en": "Senan",
          "es": "Senan",
          "ca": "Senan"
        }
      },
      {
        "code": "044",
        "names": {
          "en": "Sénia, La",
          "es": "Sénia, La",
          "ca": "Sénia, La"
        }
      },
      {
        "code": "147",
        "names": {
          "en": "Solivella",
          "es": "Solivella",
          "ca": "Solivella"
        }
      },
      {
        "code": "148",
        "names": {
          "en": "Tarragona",
          "es": "Tarragona",
          "ca": "Tarragona"
        }
      },
      {
        "code": "149",
        "names": {
          "en": "Tivenys",
          "es": "Tivenys",
          "ca": "Tivenys"
        }
      },
      {
        "code": "150",
        "names": {
          "en": "Tivissa",
          "es": "Tivissa",
          "ca": "Tivissa"
        }
      },
      {
        "code": "151",
        "names": {
          "en": "Torre de Fontaubella, La",
          "es": "Torre de Fontaubella, La",
          "ca": "Torre de Fontaubella, La"
        }
      },
      {
        "code": "152",
        "names": {
          "en": "Torre de l'Espanyol, La",
          "es": "Torre de l'Espanyol, La",
          "ca": "Torre de l'Espanyol, La"
        }
      },
      {
        "code": "153",
        "names": {
          "en": "Torredembarra",
          "es": "Torredembarra",
          "ca": "Torredembarra"
        }
      },
      {
        "code": "154",
        "names": {
          "en": "Torroja del Priorat",
          "es": "Torroja del Priorat",
          "ca": "Torroja del Priorat"
        }
      },
      {
        "code": "155",
        "names": {
          "en": "Tortosa",
          "es": "Tortosa",
          "ca": "Tortosa"
        }
      },
      {
        "code": "156",
        "names": {
          "en": "Ulldecona",
          "es": "Ulldecona",
          "ca": "Ulldecona"
        }
      },
      {
        "code": "157",
        "names": {
          "en": "Ulldemolins",
          "es": "Ulldemolins",
          "ca": "Ulldemolins"
        }
      },
      {
        "code": "158",
        "names": {
          "en": "Vallclara",
          "es": "Vallclara",
          "ca": "Vallclara"
        }
      },
      {
        "code": "159",
        "names": {
          "en": "Vallfogona de Riucorb",
          "es": "Vallfogona de Riucorb",
          "ca": "Vallfogona de Riucorb"
        }
      },
      {
        "code": "160",
        "names": {
          "en": "Vallmoll",
          "es": "Vallmoll",
          "ca": "Vallmoll"
        }
      },
      {
        "code": "161",
        "names": {
          "en": "Valls",
          "es": "Valls",
          "ca": "Valls"
        }
      },
      {
        "code": "162",
        "names": {
          "en": "Vandellòs i l'Hospitalet de l'Infant",
          "es": "Vandellòs i l'Hospitalet de l'Infant",
          "ca": "Vandellòs i l'Hospitalet de l'Infant"
        }
      },
      {
        "code": "163",
        "names": {
          "en": "Vendrell, El",
          "es": "Vendrell, El",
          "ca": "Vendrell, El"
        }
      },
      {
        "code": "164",
        "names": {
          "en": "Vespella de Gaià",
          "es": "Vespella de Gaià",
          "ca": "Vespella de Gaià"
        }
      },
      {
        "code": "165",
        "names": {
          "en": "Vilabella",
          "es": "Vilabella",
          "ca": "Vilabella"
        }
      },
      {
        "code": "175",
        "names": {
          "en": "Vilalba dels Arcs",
          "es": "Vilalba dels Arcs",
          "ca": "Vilalba dels Arcs"
        }
      },
      {
        "code": "166",
        "names": {
          "en": "Vilallonga del Camp",
          "es": "Vilallonga del Camp",
          "ca": "Vilallonga del Camp"
        }
      },
      {
        "code": "168",
        "names": {
          "en": "Vilanova de Prades",
          "es": "Vilanova de Prades",
          "ca": "Vilanova de Prades"
        }
      },
      {
        "code": "167",
        "names": {
          "en": "Vilanova d'Escornalbou",
          "es": "Vilanova d'Escornalbou",
          "ca": "Vilanova d'Escornalbou"
        }
      },
      {
        "code": "169",
        "names": {
          "en": "Vilaplana",
          "es": "Vilaplana",
          "ca": "Vilaplana"
        }
      },
      {
        "code": "170",
        "names": {
          "en": "Vila-rodona",
          "es": "Vila-rodona",
          "ca": "Vila-rodona"
        }
      },
      {
        "code": "171",
        "names": {
          "en": "Vila-seca",
          "es": "Vila-seca",
          "ca": "Vila-seca"
        }
      },
      {
        "code": "172",
        "names": {
          "en": "Vilaverd",
          "es": "Vilaverd",
          "ca": "Vilaverd"
        }
      },
      {
        "code": "173",
        "names": {
          "en": "Vilella Alta, La",
          "es": "Vilella Alta, La",
          "ca": "Vilella Alta, La"
        }
      },
      {
        "code": "174",
        "names": {
          "en": "Vilella Baixa, La",
          "es": "Vilella Baixa, La",
          "ca": "Vilella Baixa, La"
        }
      },
      {
        "code": "176",
        "names": {
          "en": "Vimbodí i Poblet",
          "es": "Vimbodí i Poblet",
          "ca": "Vimbodí i Poblet"
        }
      },
      {
        "code": "177",
        "names": {
          "en": "Vinebre",
          "es": "Vinebre",
          "ca": "Vinebre"
        }
      },
      {
        "code": "178",
        "names": {
          "en": "Vinyols i els Arcs",
          "es": "Vinyols i els Arcs",
          "ca": "Vinyols i els Arcs"
        }
      },
      {
        "code": "052",
        "names": {
          "en": "Xerta",
          "es": "Xerta",
          "ca": "Xerta"
        }
      }
    ],
    "shelters": [
      {
        "id": "14",
        "name": "Local social Esplai",
        "address": "Av. de l'esplai, 50",
        "latitude": 41.2618118,
        "longitude": 1.46153282,
        "openHours": "10:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "18",
        "name": "Plaça Raval Nova",
        "address": "Pl. Raval Nova",
        "latitude": 40.82304103,
        "longitude": 0.50108599,
        "openHours": "Infedinit",
        "hasWater": true
      },
      {
        "id": "19",
        "name": "Plaça del Quarter",
        "address": "Pl. del Quarter",
        "latitude": 41.28675851,
        "longitude": 1.2527454,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "24",
        "name": "Centre cívic Mas Abelló",
        "address": "C. Mas del Carpa, 4, 43204 Reus, Tarragona",
        "latitude": 41.15055967,
        "longitude": 1.11862606,
        "openHours": "dl. a dv. 08:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "44",
        "name": "Pisicina municipal Camarles",
        "address": "Camí de la Gravera",
        "latitude": 40.77431618,
        "longitude": 0.66944925,
        "openHours": "09:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "47",
        "name": "Piscines municipals de L'Aldea",
        "address": "Av. Francesc Robert Graupera, s/n",
        "latitude": 40.74448844,
        "longitude": 0.62138851,
        "openHours": "17:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "48",
        "name": "Piscina Vandellòs",
        "address": "C. de les Flors",
        "latitude": 41.01841344,
        "longitude": 0.83184656,
        "openHours": "12:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "55",
        "name": "Biblioteca Central Xavier Amorós",
        "address": "C. de l'Escorxador, 1, 43202 Reus, Tarragona",
        "latitude": 41.15403914,
        "longitude": 1.10014809,
        "openHours": "dl. a dj. 10:00 - 14:00 i 17:00 - 20:00 | dv. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "75",
        "name": "Piscina Masboquera",
        "address": "C. de Baix",
        "latitude": 41.01934912,
        "longitude": 0.8578454,
        "openHours": "12:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "79",
        "name": "Centre cívic Bonavista",
        "address": "C. Onze, 13, Bonavista, 43100 Tarragona",
        "latitude": 41.12070837,
        "longitude": 1.19370145,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "93",
        "name": "Estació d'autobusos",
        "address": "Camí de les Hortes, 8",
        "latitude": 41.08864814,
        "longitude": 0.64457194,
        "openHours": "06:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "94",
        "name": "Ajuntament",
        "address": "Av. Catalunya, 8",
        "latitude": 41.17418029,
        "longitude": 1.27258125,
        "openHours": "dl. a dv. 09:00  - 14:00 | dt. 16:30 - 18:30",
        "hasWater": true
      },
      {
        "id": "98",
        "name": "Camp de Mart",
        "address": "Av. Catalunya, 43002 Tarragona",
        "latitude": 41.11992822,
        "longitude": 1.25514211,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "113",
        "name": "Piscina municipal",
        "address": "Ctra. de Castellvell del Camp a Reus, 1",
        "latitude": 41.17975873,
        "longitude": 1.09936283,
        "openHours": "11:30 - 20:30",
        "hasWater": true
      },
      {
        "id": "126",
        "name": "La Palma",
        "address": "C. Ample, 75, 43202 Reus, Tarragona",
        "latitude": 41.16083214,
        "longitude": 1.10277371,
        "openHours": "dl. a ds. 14:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "137",
        "name": "Piscina municipal",
        "address": "Ctra. del Molar a Garcia, s/n",
        "latitude": 41.16345134,
        "longitude": 0.70361532,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "139",
        "name": "Parc Hort de Cruells",
        "address": "Parc Hort de Cruells",
        "latitude": 40.8178798,
        "longitude": 0.50669657,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "141",
        "name": "Biblioteca Alfons Maseras",
        "address": "C. Germanor, 8",
        "latitude": 41.2979244,
        "longitude": 1.5600928,
        "openHours": "10:00 - 16:00",
        "hasWater": false
      },
      {
        "id": "166",
        "name": "Piscina municipal",
        "address": "C. Joan Manel Serrat, s/n",
        "latitude": 41.24681982,
        "longitude": 1.24655856,
        "openHours": "10:00 - 13:00 i 16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "183",
        "name": "Piscina municipal",
        "address": "Ctra. de Poblet",
        "latitude": 41.45290679,
        "longitude": 1.1773398,
        "openHours": "09:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "194",
        "name": "Casal pirenc",
        "address": "C. Sant Sebastià, s/n",
        "latitude": 41.4237,
        "longitude": 1.20321,
        "openHours": "11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "195",
        "name": "Casal municipal",
        "address": "Av. Catalunya, 2",
        "latitude": 41.2073674,
        "longitude": 1.24749148,
        "openHours": "09:00 - 21:00",
        "hasWater": false
      },
      {
        "id": "196",
        "name": "OMAC Ponent",
        "address": "C. de Tortosa, 39, 43006 Tarragona",
        "latitude": 41.12278168,
        "longitude": 1.21843055,
        "openHours": "09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "198",
        "name": "Casal cívic Reus - La Rambla (GENCAT)",
        "address": "Riera d'Aragó, 11, 43204 Reus, Tarragona",
        "latitude": 41.15447,
        "longitude": 1.11251035,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | ds. i dg. 10:00 a 14:00  || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "199",
        "name": "Piscina municipal de Bràfim",
        "address": "Camí de l'Ermita",
        "latitude": 41.26692707,
        "longitude": 1.34823067,
        "openHours": "12:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "209",
        "name": "Biblioteca Delta de l'Ebre",
        "address": "Av. 1 d'octubre",
        "latitude": 40.72123953,
        "longitude": 0.72165573,
        "openHours": "10:00 - 13:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "212",
        "name": "Casal Cívic i Comunitari Tortosa",
        "address": "C. Alfara de Carles, 27-33",
        "latitude": 40.81469398,
        "longitude": 0.51671331,
        "openHours": "dl. a dv. 09:00 - 21:00 | dg. 10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "223",
        "name": "Parc Barrau",
        "address": "C. Francesc Macià",
        "latitude": 41.28917615,
        "longitude": 1.25705824,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "224",
        "name": "Centre cívic",
        "address": "C. de la Saltadora, 26, 43363 Ulldemolins, Tarragona",
        "latitude": 41.32147278,
        "longitude": 0.87631266,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "227",
        "name": "Parc del Carrer de Romaní",
        "address": "C. del Romaní, 21, 43206 Reus, Tarragona",
        "latitude": 41.15297592,
        "longitude": 1.09486974,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "236",
        "name": "Biblioteca Mercè Lleixà",
        "address": "Urb. Torre d'en Gil",
        "latitude": 40.81996071,
        "longitude": 0.4953293,
        "openHours": "dl. a dv. 09:00 - 13:30 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "255",
        "name": "Piscina Hospitalet de L'Infant",
        "address": "C. de la Porrassa, 17",
        "latitude": 40.99181398,
        "longitude": 0.91374927,
        "openHours": "08:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "264",
        "name": "Plaça Europa",
        "address": "Pl. d'Europa, 43205 Reus, Tarragona",
        "latitude": 41.14657027,
        "longitude": 1.11009157,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "278",
        "name": "Casal Cívic i Comunitari Tarragona",
        "address": "C. d'en Francesc Bastos, 19",
        "latitude": 41.1135871,
        "longitude": 1.2411954,
        "openHours": "dl. a dv. 09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "286",
        "name": "Plaça de la Nevera",
        "address": "C. Francesc Rispa i Perpinyà",
        "latitude": 41.143924,
        "longitude": 0.822558,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "290",
        "name": "Espai Jove KESSE",
        "address": "C. Sant Antoni Maria Claret, 12-14",
        "latitude": 41.11978362,
        "longitude": 1.24698313,
        "openHours": "16:30 - 20:30",
        "hasWater": true
      },
      {
        "id": "295",
        "name": "ÈPOCA (Espai polivalent de la Canonja)",
        "address": "Rbla. 15 d'Abril, 43110 la Canonja",
        "latitude": 41.1203806,
        "longitude": 1.1804432,
        "openHours": "dl. a dv. 09:00 - 13:00 i 15:30 - 19:00",
        "hasWater": true
      },
      {
        "id": "308",
        "name": "Centre cívic El Centru",
        "address": "Av. Catalunya, 30",
        "latitude": 41.26791774,
        "longitude": 1.33972879,
        "openHours": "08:00 - 22:00",
        "hasWater": false
      },
      {
        "id": "314",
        "name": "Parc del riu",
        "address": "Parc del Riu",
        "latitude": 40.72130681,
        "longitude": 0.69973254,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "323",
        "name": "Casal Cívic i Comunitari Reus - Sant Josep Obrer",
        "address": "C. Mas del Pellicer, bloc 55 (Sant Josep Obrer)",
        "latitude": 41.1475638,
        "longitude": 1.1173147,
        "openHours": "dl. a dv. 09:00 - 14:00 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "325",
        "name": "Local social",
        "address": "C. Germà Saperas, 15",
        "latitude": 41.29373433,
        "longitude": 1.30561406,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "331",
        "name": "Ajuntament de Tortosa",
        "address": "Pl. Espanya, s/n",
        "latitude": 40.81109518,
        "longitude": 0.52079188,
        "openHours": "dl. a dv. 07:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "340",
        "name": "Centre d'Art Cal Massó",
        "address": "C. de Pròsper de Bofarull, 7, 43202 Reus, Tarragona",
        "latitude": 41.15855329,
        "longitude": 1.10196642,
        "openHours": "dc. a dv. 18:00 - 22:00 | ds. 12:00 - 15:00 i 18:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "342",
        "name": "Antigues Escoles",
        "address": "C. Arrabal, 2-10",
        "latitude": 41.01873748,
        "longitude": 0.85738321,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "343",
        "name": "Centre esportiu del Delta",
        "address": "Av. del Canal",
        "latitude": 40.72478676,
        "longitude": 0.72649401,
        "openHours": "07:00 - 21:30",
        "hasWater": true
      },
      {
        "id": "348",
        "name": "Piscina municipal",
        "address": "Pg. de la Muralla",
        "latitude": 41.53286644,
        "longitude": 1.38716072,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "370",
        "name": "Les antigues Escoles",
        "address": "C. Nou",
        "latitude": 41.01878994,
        "longitude": 0.88660513,
        "openHours": "09:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "371",
        "name": "Institut municipal d'Educació (IMET)",
        "address": "C. Ramón y Cajal, 70, 43005 Tarragona",
        "latitude": 41.11621591,
        "longitude": 1.24195558,
        "openHours": "09:00 - 15:00",
        "hasWater": false
      },
      {
        "id": "374",
        "name": "Parc Mas Carandell",
        "address": "C. de Terol, 8",
        "latitude": 41.16207275,
        "longitude": 1.09328731,
        "openHours": "Juny-Agost: 08:00 - 22:00 || Setembre: 08:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "379",
        "name": "Parc de Sant Pere i Sant Pau",
        "address": "Urb. Pedrol, 13, 43007 Tarragona",
        "latitude": 41.13406753,
        "longitude": 1.25000366,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "383",
        "name": "Sala 1 d'octubre",
        "address": "C. Raval de la Creu, 9",
        "latitude": 41.395593,
        "longitude": 1.275454,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "388",
        "name": "Vestíbul de l'Ajuntament de Valls",
        "address": "Pl. del Blat, 1",
        "latitude": 41.28431552,
        "longitude": 1.2477455,
        "openHours": "dl. a dv. 09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "391",
        "name": "Casal municipal",
        "address": "C. Mossèn Miquel, 18",
        "latitude": 40.67165396,
        "longitude": 0.52087754,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "393",
        "name": "Parc de la ciutat",
        "address": "C. Carles Buigas",
        "latitude": 41.07306655,
        "longitude": 1.14778466,
        "openHours": "08:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "408",
        "name": "Plaça de les Escudelles",
        "address": "Pl. de les Escudelles",
        "latitude": 41.28336198,
        "longitude": 1.24878648,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "409",
        "name": "Sala de ball",
        "address": "Av. la Vall, s/n",
        "latitude": 41.2422771,
        "longitude": 0.9468225,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "410",
        "name": "Plaça Bonet",
        "address": "C. Barcelona",
        "latitude": 41.07608943,
        "longitude": 1.13249548,
        "openHours": "01:00 - 24:00",
        "hasWater": false
      },
      {
        "id": "412",
        "name": "Parc Fitolaca",
        "address": "C. Josep Maria Alomà",
        "latitude": 41.1267614,
        "longitude": 1.24015564,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "414",
        "name": "Piscina municipal",
        "address": "Av. Pla de la Fira, s/n",
        "latitude": 40.87648979,
        "longitude": 0.70965886,
        "openHours": "Juliol i agost: dl. a ds. 12:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "422",
        "name": "Piscina municipal de Gandesa",
        "address": "Av. Joan Perucho, 1",
        "latitude": 41.05858967,
        "longitude": 0.4398056,
        "openHours": "11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "427",
        "name": "Piscina pública municipal de Banyeres del Penedès",
        "address": "C. Dos Hermanas, 2",
        "latitude": 41.27648383,
        "longitude": 1.5824701,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "441",
        "name": "Biblioteca municipal",
        "address": "Ptge. d'1 d'octubre",
        "latitude": 41.11298526,
        "longitude": 1.03769358,
        "openHours": "dl. a dv. 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "463",
        "name": "Biblioteca municipal Marina Capdevila",
        "address": "C. Sant Joaquim, 1",
        "latitude": 41.18127172,
        "longitude": 1.09608697,
        "openHours": "dl. i dc. 16:00 - 20:00 | dt., dj. i dv. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "467",
        "name": "Biblioteca de Vilallonga del Camp",
        "address": "Ctra. de Valls, 1, primer pis, 43141 Vilallonga del Camp, Tarragona",
        "latitude": 41.21071001,
        "longitude": 1.20741793,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "472",
        "name": "Local social Can Gordei",
        "address": "Av. Can Gordei, 25",
        "latitude": 41.26376012,
        "longitude": 1.47451555,
        "openHours": "10:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "477",
        "name": "Parc del Santuari de Misericòrdia",
        "address": "Pl. Santuari Misericòrdia, s/n",
        "latitude": 41.14290671,
        "longitude": 1.09969558,
        "openHours": "Juny-Agost: 08:00 - 22:00 || Setembre: 08:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "480",
        "name": "Passeig Prim",
        "address": "Pg. de Prim, 43202 Reus, Tarragona",
        "latitude": 41.15223546,
        "longitude": 1.10315538,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "495",
        "name": "Mercat Central",
        "address": "C. de Josep Sardà i Cailà, s/n, 43201 Reus, Tarragona",
        "latitude": 41.15699738,
        "longitude": 1.10307016,
        "openHours": "dl., dt., dc. i ds. 08:00 - 15:30 | dj. i dv. 08:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "513",
        "name": "Sala d'exposicions 1 d'octubre",
        "address": "C. Comte de Rius, 10",
        "latitude": 41.26483199,
        "longitude": 0.90520501,
        "openHours": "12:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "524",
        "name": "Piscina pública municipal",
        "address": "C. Johan Cruyff",
        "latitude": 41.56427737,
        "longitude": 1.23772201,
        "openHours": "11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "527",
        "name": "Oficina d'Informació i Turisme",
        "address": "C. de la Cort, 3",
        "latitude": 41.28440133,
        "longitude": 1.24801467,
        "openHours": "dl. a ds. 09:00 - 14:00 i 17:00 - 19:00 | dg. 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "549",
        "name": "Biblioteca Pere Anguera",
        "address": "C. de Joan Salvat Papasseit, 14, 43204 Reus, Tarragona",
        "latitude": 41.1441847,
        "longitude": 1.11758267,
        "openHours": "dl. a dj. 17:00 - 20:00 | dv. 10:00 - 14:01",
        "hasWater": true
      },
      {
        "id": "550",
        "name": "Llar de jubilats els Arcs",
        "address": "C. Josep Maria Folch i Torres, 5",
        "latitude": 41.06856869,
        "longitude": 1.06216582,
        "openHours": "dl. a dv. 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "556",
        "name": "Pavelló Xavi Tondo",
        "address": "Pg. President Tarradellas, 2-6",
        "latitude": 41.29550254,
        "longitude": 1.259988,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "562",
        "name": "Zona pícnic Passeig Marítim",
        "address": "Pg. Marítim - Riumar",
        "latitude": 40.72822369,
        "longitude": 0.83996974,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "593",
        "name": "Parc José del Pas",
        "address": "Pg. Paco del Chapero",
        "latitude": 40.71152759,
        "longitude": 0.73976364,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "595",
        "name": "Palau municipal",
        "address": "Pl. de la Font, 1",
        "latitude": 41.12470667,
        "longitude": 1.20452593,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "596",
        "name": "Biblioteca La Canonja",
        "address": "Pl. del Castell, 1, 43110 la Canonja",
        "latitude": 41.11949404,
        "longitude": 1.18320823,
        "openHours": "09:00 - 13:00 i 16:00 - 20:00 || Agost tancat",
        "hasWater": true
      },
      {
        "id": "611",
        "name": "Casal del Maig",
        "address": "C. Centre, 6",
        "latitude": 41.13696156,
        "longitude": 0.6495972,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "617",
        "name": "Molí dels Mirons",
        "address": "C. Reis Catòlics",
        "latitude": 40.72392967,
        "longitude": 0.68225204,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "618",
        "name": "Passeig dels Caputxins",
        "address": "Pg. dels Caputxins",
        "latitude": 41.28760134,
        "longitude": 1.25161472,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "622",
        "name": "Casal de l'Era",
        "address": "Av. Carretera, 35, Els Guiamets",
        "latitude": 41.10134976,
        "longitude": 0.75254093,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "631",
        "name": "Centre cívic Sant Salvador",
        "address": "Av. dels Pins, s/n, 43130 Sant Salvador, Tarragona",
        "latitude": 41.16195149,
        "longitude": 1.24349458,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "642",
        "name": "Piscina municipal",
        "address": "Av. Duc de Cardona, 13, 43363 Ulldemolins, Tarragona",
        "latitude": 41.31945671,
        "longitude": 0.87960898,
        "openHours": "10:00 - 19:30",
        "hasWater": true
      },
      {
        "id": "643",
        "name": "Piscina municipal",
        "address": "C. Margarita Sevil, s/n",
        "latitude": 41.18623048,
        "longitude": 0.56743697,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "650",
        "name": "Bosquet del Tancat",
        "address": "Av. de Reus, s/n",
        "latitude": 41.1467852,
        "longitude": 0.82479773,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "652",
        "name": "Piscina municipal",
        "address": "C. Marinada, 8",
        "latitude": 41.2944072,
        "longitude": 1.5628793,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "657",
        "name": "Parc de la Reconciliació",
        "address": "Via Augusta, 43003 Tarragona",
        "latitude": 41.11609593,
        "longitude": 1.2579699,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "661",
        "name": "Plaça Eliseo Vives - Riumar",
        "address": "Pl. Eliseo Vives",
        "latitude": 40.72379212,
        "longitude": 0.83788163,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "663",
        "name": "Càmping Alberg municipal de Tivissa",
        "address": "C. Foig, 3",
        "latitude": 41.04174279,
        "longitude": 0.73870651,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "672",
        "name": "Local jove",
        "address": "C. Casal de Vila-rodona, s/n",
        "latitude": 41.31035224,
        "longitude": 1.35777587,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "675",
        "name": "El Cafè de La Torre",
        "address": "C. Major, 5",
        "latitude": 41.12465962,
        "longitude": 0.86387078,
        "openHours": "09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "676",
        "name": "Parc Manel Domenech",
        "address": "Pg. Manel Cid",
        "latitude": 40.82035514,
        "longitude": 0.49592082,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "677",
        "name": "Biblioteca Tirant lo Balnc",
        "address": "C. Unió, 30",
        "latitude": 41.24366631,
        "longitude": 1.2489779,
        "openHours": "12:00 - 17:00",
        "hasWater": true
      },
      {
        "id": "693",
        "name": "Piscina municipal",
        "address": "C. Llaberia, 5",
        "latitude": 41.10111175,
        "longitude": 0.78341391,
        "openHours": "12:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "695",
        "name": "Plaça passeig Clariana",
        "address": "Pg. Clariana",
        "latitude": 41.27989109,
        "longitude": 1.23900104,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "698",
        "name": "Centre cívic Les Comarques",
        "address": "C. de la Vall d'Aran, 1",
        "latitude": 41.28454628,
        "longitude": 1.24195257,
        "openHours": "dl. a dv. 16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "701",
        "name": "Piscina municipal",
        "address": "C. Pagesia Catalana, s/n",
        "latitude": 41.30958958,
        "longitude": 1.35706482,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "704",
        "name": "Piscina de Nulles",
        "address": "C. de la piscina, s/n",
        "latitude": 41.25015963,
        "longitude": 1.29639011,
        "openHours": "09:00 - 23:00",
        "hasWater": true
      },
      {
        "id": "710",
        "name": "Centre cívic Ponent",
        "address": "Av. dels Països Catalans, 106, 43205 Reus, Tarragona",
        "latitude": 41.1515604,
        "longitude": 1.09805221,
        "openHours": "Juliol: dl. a dv. 08:00 - 22:00 || Agost: 08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "712",
        "name": "OMAC Centre",
        "address": "Rbla. Nova, 59, 43003 Tarragona",
        "latitude": 41.11694578,
        "longitude": 1.2527736,
        "openHours": "09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "725",
        "name": "Plaça de la Xamora",
        "address": "Pl. de la Xamora",
        "latitude": 41.29163815,
        "longitude": 1.25204562,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "731",
        "name": "Parc de Bonavista",
        "address": "C. Valencia, 227, 43006 Tarragona",
        "latitude": 41.11507572,
        "longitude": 1.19900153,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "742",
        "name": "Biblioteca municipal Mn. Ramon Muntanyola",
        "address": "C. de Torres Jordi, 16",
        "latitude": 41.39632894,
        "longitude": 1.10366417,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "748",
        "name": "Parc infantil dos de vuit",
        "address": "C. Dos de vuit",
        "latitude": 41.29660368,
        "longitude": 1.25781704,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "752",
        "name": "Piscina municipal",
        "address": "Av. Generalitat, s/n (zona d'equipaments)",
        "latitude": 40.81370609,
        "longitude": 0.71013736,
        "openHours": "dl. a dv. 15:00 - 20:00 | ds. 10:00 - 14:00 i 15:00 - 20:00 | dg. 10:00 - 14:00",
        "hasWater": false
      },
      {
        "id": "753",
        "name": "Parc d’Angel Guimerà",
        "address": "C. d'Àngel Guimerà, 31, 43202 Reus, Tarragona",
        "latitude": 41.15816547,
        "longitude": 1.09737713,
        "openHours": "Juny-Agost: 08:00 - 22:00 || Setembre: 08:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "755",
        "name": "Parc Rodriguez de la Fuente",
        "address": "C. Gran Canaria",
        "latitude": 41.12132076,
        "longitude": 1.2143479,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "756",
        "name": "Centre cultural",
        "address": "Pl. de l'1 d'Octubre",
        "latitude": 41.17575238,
        "longitude": 1.32765961,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "769",
        "name": "Piscina municipal d'Aldover",
        "address": "Part. \"El Riu\"",
        "latitude": 40.88051256,
        "longitude": 0.50427274,
        "openHours": "11:00 - 14:00 i 17:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "799",
        "name": "Sala de plens de la Casa de la vila",
        "address": "Pl. de la Vila, 1",
        "latitude": 41.12082169,
        "longitude": 1.0033502,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "800",
        "name": "Biblioteca municipal de Banyeres del Penedès Ernest Lluch",
        "address": "C. Saragossa, s/n",
        "latitude": 41.2789843,
        "longitude": 1.5807527,
        "openHours": "09:15 - 13:30 i 16:30 - 19:00",
        "hasWater": false
      },
      {
        "id": "805",
        "name": "Parc infantil de Sant Francesc",
        "address": "Pl. Sant Francesc",
        "latitude": 41.28378379,
        "longitude": 1.25176322,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "808",
        "name": "Parc Tirant lo Blanc",
        "address": "C. de Roger de Llúria, 43206 Reus, Tarragona",
        "latitude": 41.15821866,
        "longitude": 1.08802869,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "812",
        "name": "Centre cívic municipal Llevant",
        "address": "Pl. Horts del Canonges, 1, 43204 Reus, Tarragona",
        "latitude": 41.15634217,
        "longitude": 1.11425355,
        "openHours": "Juliol: dl. a dv. 08:00- 22:00 || Agost: dl. a dv. 08:00 a 15:00 || Tancat del 16 al 30 d'agost",
        "hasWater": true
      },
      {
        "id": "829",
        "name": "Museu de Valls",
        "address": "Pg. dels Caputxins, 18",
        "latitude": 41.28884745,
        "longitude": 1.25199501,
        "openHours": "dt. 17:00 - 20:00 |dc. a ds. 11:00 - 14:00 i 17:00 - 20:00 | dg. 11:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "839",
        "name": "Arbreda carrer Tauste",
        "address": "C. Tauste",
        "latitude": 41.0769993,
        "longitude": 1.12875103,
        "openHours": "01:00 - 24:00",
        "hasWater": false
      },
      {
        "id": "851",
        "name": "Societat",
        "address": "Ctra. de Montblanc a Artesa, 78",
        "latitude": 41.45951,
        "longitude": 1.17864,
        "openHours": "10:00 - 13:00",
        "hasWater": true
      },
      {
        "id": "858",
        "name": "Poliesportiu Joan Mestre",
        "address": "Ctra. Alcolea, s/n",
        "latitude": 41.16716186,
        "longitude": 0.97754947,
        "openHours": "12:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "861",
        "name": "Local Social",
        "address": "C. Major, 12",
        "latitude": 41.54305183,
        "longitude": 1.3009958,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "869",
        "name": "Piscines municipals",
        "address": "C. del Bassot, s/n",
        "latitude": 41.26733061,
        "longitude": 0.90437623,
        "openHours": "11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "881",
        "name": "Sala Polivalent del Pavelló Cobert Esportiu municipal",
        "address": "C. Les flors, 34",
        "latitude": 41.01821799,
        "longitude": 0.83243648,
        "openHours": "10:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "890",
        "name": "Centre esportiu municipal Bonavista",
        "address": "C. W-Carretera de Reus, 2A, 43006 Tarragona",
        "latitude": 41.12267081,
        "longitude": 1.19562433,
        "openHours": "08:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "891",
        "name": "Sala polivalent Urb. Pins Manous",
        "address": "C. Barcelonès, 5, Urb. Pins Manous",
        "latitude": 41.15033865,
        "longitude": 1.27579549,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "914",
        "name": "Casal social",
        "address": "Av. Catalunya, 43 (pl. Prayssac)",
        "latitude": 41.26721209,
        "longitude": 1.3393324,
        "openHours": "10:00 - 13:00",
        "hasWater": false
      },
      {
        "id": "923",
        "name": "Llar dels jubilats",
        "address": "C. Francesc Macià, 60",
        "latitude": 41.0978221,
        "longitude": 0.65348202,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "933",
        "name": "Casal Cívic i Comunitari Alcanar",
        "address": "Pl. de Lluís Companys, s/n",
        "latitude": 40.5403296,
        "longitude": 0.4605183,
        "openHours": "Juliol: dl. a dv. 09:00 - 13:00 i 15:00 - 21:00 | ds. 10:00 - 13:30 i 16:00 - 21:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "955",
        "name": "Piscina municipal de Pratdip",
        "address": "Av. Catalunya, s/n",
        "latitude": 41.05029776,
        "longitude": 0.87252059,
        "openHours": "11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "958",
        "name": "Passeig Sunyer",
        "address": "Pg. de Sunyer, 20-16, 43202 Reus, Tarragona",
        "latitude": 41.15673873,
        "longitude": 1.10156334,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "965",
        "name": "Llar d'avis",
        "address": "C. Saragossa, s/n",
        "latitude": 41.27894628,
        "longitude": 1.58079927,
        "openHours": "09:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "968",
        "name": "Casal municipal",
        "address": "C. Mossèn Miquel, 16",
        "latitude": 40.6715716,
        "longitude": 0.52081332,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "986",
        "name": "Centre esportiu municipal Riu Clar",
        "address": "C. B, 10A, 43006 Tarragona",
        "latitude": 41.11993024,
        "longitude": 1.22186605,
        "openHours": "09:30 - 21:00",
        "hasWater": true
      },
      {
        "id": "993",
        "name": "Piscina municipal Torre d'en Guiu",
        "address": "C. Masieta Queralt, 506",
        "latitude": 41.1766407,
        "longitude": 1.3281783,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1004",
        "name": "Casa de Cultura de Mont-roig",
        "address": "C. Mare de Deu de la Roca, 5",
        "latitude": 41.08747805,
        "longitude": 0.9579948,
        "openHours": "09:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1008",
        "name": "Parc del Trenet",
        "address": "Av. dels Països Catalans, 209V, 43205 Reus, Tarragona",
        "latitude": 41.14473388,
        "longitude": 1.0989199,
        "openHours": "Juny-Agost: 08:00 - 22:00 || Setembre: 08:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1011",
        "name": "Centre cultural",
        "address": "Pl. Catalunya, 7",
        "latitude": 41.28221653,
        "longitude": 0.665758,
        "openHours": "08:00 - 23:00",
        "hasWater": true
      },
      {
        "id": "1013",
        "name": "Parc de Saavedra",
        "address": "Av. Catalunya, 2C, 43002 Tarragona",
        "latitude": 41.11886214,
        "longitude": 1.25407955,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1014",
        "name": "Piscina municipal",
        "address": "C. Valldemur",
        "latitude": 41.4092116,
        "longitude": 1.2282938,
        "openHours": "12:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1029",
        "name": "Instal·lacions esportives Claudio Flores",
        "address": "Av. de la Pau",
        "latitude": 40.72730123,
        "longitude": 0.70044645,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1030",
        "name": "Casa de cultura",
        "address": "Av. de Sant Jordi, 4",
        "latitude": 41.12111618,
        "longitude": 1.00461955,
        "openHours": "16:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1033",
        "name": "Passeig de l'Estació",
        "address": "Pg. de l'Estació",
        "latitude": 41.28767259,
        "longitude": 1.25628094,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1034",
        "name": "Mercat del Carrilet",
        "address": "Av. Jaume I, s/n, 43204 Reus, Tarragona",
        "latitude": 41.14879638,
        "longitude": 1.11128223,
        "openHours": "dl., dt., dc., dj. i ds. 07:30 - 14:00 | dv. 17:00 - 23:00",
        "hasWater": true
      },
      {
        "id": "1048",
        "name": "Piscina municipal",
        "address": "Av. Generalitat, 15",
        "latitude": 41.14307248,
        "longitude": 0.81889427,
        "openHours": "12:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1054",
        "name": "Local social",
        "address": "Av. Duc de Cardona, 13, 43363 Ulldemolins, Tarragona",
        "latitude": 41.31983375,
        "longitude": 0.87913762,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1061",
        "name": "Casal de jubilats de L'Hospitalet de L'Infant",
        "address": "C. Alamanda, 6",
        "latitude": 40.99305501,
        "longitude": 0.9195187,
        "openHours": "09:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1068",
        "name": "Piscina municipal",
        "address": "C. de la piscina, s/n",
        "latitude": 41.21515523,
        "longitude": 0.73001309,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1070",
        "name": "Parc Paco del Chapero",
        "address": "Pg. Paco del Chapero",
        "latitude": 40.7111664,
        "longitude": 0.74697846,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1071",
        "name": "Casal de Joves Vandellòs",
        "address": "Ptge. Cal Marino, s/n",
        "latitude": 41.01825281,
        "longitude": 0.83228396,
        "openHours": "18:00 - 00:00",
        "hasWater": true
      },
      {
        "id": "1074",
        "name": "Biblioteca Municipal de la Nou de Gaià",
        "address": "C. Castell, 8, 2n pis",
        "latitude": 41.18327109,
        "longitude": 1.37326562,
        "openHours": "dl. a dv. 10:00 - 13:30 i 16:30 - 19:30",
        "hasWater": false
      },
      {
        "id": "1101",
        "name": "Casal municipal del Milà",
        "address": "C. Santa Úrsula, 4",
        "latitude": 41.248384,
        "longitude": 1.20723972,
        "openHours": "08:30 - 15:00",
        "hasWater": true
      },
      {
        "id": "1116",
        "name": "Casal Puigpelatenc",
        "address": "C. Major, s/n",
        "latitude": 41.2775794,
        "longitude": 1.30007628,
        "openHours": "09:00 - 18:00",
        "hasWater": true
      },
      {
        "id": "1118",
        "name": "Parc de les Amèriques",
        "address": "Las Américas, 43007 Tarragona",
        "latitude": 41.13699097,
        "longitude": 1.25084985,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1131",
        "name": "Museu de Reus ( Salvador Vilaseca)",
        "address": "Raval de Santa Anna, 59, 43201 Reus, Tarragona",
        "latitude": 41.15665102,
        "longitude": 1.11059614,
        "openHours": "dt. a ds. 10:00 - 14:00 i 17:00 - 20:00 || Festius tancat",
        "hasWater": true
      },
      {
        "id": "1134",
        "name": "Piscina municipal",
        "address": "Av. Diputació, 16",
        "latitude": 41.27494888,
        "longitude": 1.49114524,
        "openHours": "10:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1135",
        "name": "Piscina municipal",
        "address": "Av. Catalunya",
        "latitude": 41.17418979,
        "longitude": 1.27323572,
        "openHours": "dl. a dg. 11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1138",
        "name": "Biblioteca pública Salvador Estrem i Fa",
        "address": "C. Baix, 41",
        "latitude": 41.14535775,
        "longitude": 0.81878812,
        "openHours": "dl., dc., dj. i dv. 10:00  - 14:00 | dt. 10:00 - 14:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1143",
        "name": "Biblioteca municipal de Constantí",
        "address": "Pl. de l'hospital, 1",
        "latitude": 41.15346752,
        "longitude": 1.21174107,
        "openHours": "dl., dt., dj. i dv. 09:30 - 14:00 | dc. 09:30 - 14:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1145",
        "name": "Piscina municipal",
        "address": "Pla de Corany, 34",
        "latitude": 40.67095924,
        "longitude": 0.51723431,
        "openHours": "11:00 -14:00 i 15:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1148",
        "name": "Parc Francolí",
        "address": "C. Joan Miró, 9, 43006 Tarragona",
        "latitude": 41.12530667,
        "longitude": 1.23340804,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1154",
        "name": "Sala polivalent",
        "address": "C. canyada, 7",
        "latitude": 41.27715159,
        "longitude": 1.0033987,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1158",
        "name": "Piscina municipal de la Torre de Fontaubella",
        "address": "C. dels esports, s/n",
        "latitude": 41.12434541,
        "longitude": 0.86334964,
        "openHours": "11:00 - 14:00 i 16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1184",
        "name": "Centre cívic del Carme",
        "address": "Pl. de la Patacada, 10, 43201 Reus, Tarragona",
        "latitude": 41.15457316,
        "longitude": 1.10494646,
        "openHours": "dl. a dv. 08:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "1185",
        "name": "Biblioteca municipal",
        "address": "C. de les Hortes, 4",
        "latitude": 41.31046369,
        "longitude": 1.35858419,
        "openHours": "dt. a dv. 10:00 - 13:00",
        "hasWater": true
      },
      {
        "id": "1206",
        "name": "Bar del Casal municipal Sant Jordi d'Aldover",
        "address": "Av. Catalunya, s/n",
        "latitude": 40.88103883,
        "longitude": 0.49932268,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1207",
        "name": "Pavelló municipal",
        "address": "Ptge. d'1 d'Octubre, s/n",
        "latitude": 41.11306518,
        "longitude": 1.03672443,
        "openHours": "dl. a dv. 09:00 - 13:00",
        "hasWater": true
      },
      {
        "id": "1211",
        "name": "Plaça dels Pins",
        "address": "Pl. dels Pins",
        "latitude": 41.29024481,
        "longitude": 1.25247438,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1225",
        "name": "Piscina pública municipal d'Alforja",
        "address": "Camí de l'Aleixar, s/n, 43365 Alforja",
        "latitude": 41.21177223,
        "longitude": 0.98063319,
        "openHours": "12:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1232",
        "name": "Centre de dia del PASS",
        "address": "C. de Misericòrdia, 14, Tarragona",
        "latitude": 41.11121007,
        "longitude": 1.24847438,
        "openHours": "10:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1240",
        "name": "Parc de Sant Jordi",
        "address": "Av. de Sant Jordi, 2, 43201 Reus, Tarragona",
        "latitude": 41.16006222,
        "longitude": 1.10717017,
        "openHours": "Juny-Agost: 08:00 - 22:00 || Setembre: 08:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1244",
        "name": "Ajuntament",
        "address": "C. Hospital, 2",
        "latitude": 41.18101287,
        "longitude": 0.56702381,
        "openHours": "09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1256",
        "name": "Parc Mas Miquel",
        "address": "C. Pau Parellada",
        "latitude": 41.28589316,
        "longitude": 1.25603359,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1267",
        "name": "Piscines municipals",
        "address": "C. Santa Madrona, s/n",
        "latitude": 41.17930447,
        "longitude": 0.35353707,
        "openHours": "11:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1272",
        "name": "Centre esportiu municipal El Serrallo",
        "address": "C. Josep Català Rufà, s/n, 43005 Tarragona",
        "latitude": 41.11165752,
        "longitude": 1.24156025,
        "openHours": "07:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1276",
        "name": "Piscina CED",
        "address": "Av. del Canal",
        "latitude": 40.72441384,
        "longitude": 0.72682671,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1286",
        "name": "Jardins Platja De Llevant",
        "address": "Pg. Jaume I, entre el Passeig i la Platja de Llevant",
        "latitude": 41.07454666,
        "longitude": 1.13617815,
        "openHours": "01:00 - 24:00",
        "hasWater": true
      },
      {
        "id": "1292",
        "name": "Parc la Col·lectiva",
        "address": "C. de Covadonga",
        "latitude": 41.12387164,
        "longitude": 1.2419006,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1294",
        "name": "Pavelló",
        "address": "C. Alcalde Tomàs Biarnés, s/n",
        "latitude": 41.18565254,
        "longitude": 0.56852545,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1295",
        "name": "Passeig de la Boca de la Mina",
        "address": "C. Barranc de la Mina, 7A, 43206 Reus, Tarragona",
        "latitude": 41.16397926,
        "longitude": 1.09539105,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1305",
        "name": "Local social",
        "address": "Pl. de la Bàscula, s/n",
        "latitude": 41.33737925,
        "longitude": 1.17722807,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1313",
        "name": "Centre cívic Migjorn",
        "address": "Riera de l'Escorial, 24, 43205 Reus, Tarragona",
        "latitude": 41.13968019,
        "longitude": 1.11688077,
        "openHours": "dl. a dv. 08:00 - 22:02",
        "hasWater": true
      },
      {
        "id": "1316",
        "name": "Piscina pública municipal",
        "address": "C. Primavera, s/n",
        "latitude": 41.13834434,
        "longitude": 0.90800404,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1326",
        "name": "Centre cultural",
        "address": "Ctra. de la Masó, s/n",
        "latitude": 41.24180312,
        "longitude": 1.25003122,
        "openHours": "12:00 - 17:00",
        "hasWater": true
      },
      {
        "id": "1330",
        "name": "Parc dels Plataners",
        "address": "Urb. Torre d'en Gil",
        "latitude": 40.8195475,
        "longitude": 0.49520934,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1331",
        "name": "Llar de Jubilats i Pensionistes",
        "address": "Pl. de l'Església, 5, 1a planta",
        "latitude": 41.39655932,
        "longitude": 1.10376743,
        "openHours": "dl., dc. i dv. 11:00 - 13:00 i 16:00 - 19:00 | dt. i dj. 16:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1342",
        "name": "Zona verda carrer Onze de Setembre",
        "address": "C. Onze de Setembre",
        "latitude": 41.29299977,
        "longitude": 1.24739727,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1350",
        "name": "Llar dels Jubilats",
        "address": "C. Sant Jaume, 2",
        "latitude": 41.13914506,
        "longitude": 1.05078653,
        "openHours": "16:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1357",
        "name": "Passeig President Companys",
        "address": "Pg. President Companys",
        "latitude": 41.29386797,
        "longitude": 1.25852588,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1360",
        "name": "Piscina pública municipal de Duesaigües",
        "address": "C. de Baix, 30",
        "latitude": 41.14554736,
        "longitude": 0.93129974,
        "openHours": "11:30 - 19:30",
        "hasWater": false
      },
      {
        "id": "1367",
        "name": "Parc Carretera Pere Mata",
        "address": "Ctra. Institut Pere Mata, 19V, 43206 Reus, Tarragona",
        "latitude": 41.16215181,
        "longitude": 1.08551133,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1369",
        "name": "Euterpe - zona esportiva",
        "address": "C. Josep Campàs, s/n",
        "latitude": 41.144596,
        "longitude": 0.819118,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1375",
        "name": "Centre Masdenverge Actiu",
        "address": "Ctra. d'Amposta, 11, 43878 Masdenverge, Tarragona",
        "latitude": 40.71910105,
        "longitude": 0.53131081,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1377",
        "name": "Piscina municipal Mas de Pallarès",
        "address": "Av. Tercera, 4, Urb. Mas de Pallarès",
        "latitude": 41.17919964,
        "longitude": 1.28361495,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1379",
        "name": "Centre cívic Torreforta",
        "address": "Pl. Tarragonès, s/n, 43006 Tarragona",
        "latitude": 41.11724044,
        "longitude": 1.21599057,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1382",
        "name": "Piscina muncipal de Miravet",
        "address": "C. Creu, 49",
        "latitude": 41.04161964,
        "longitude": 0.60055501,
        "openHours": "11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1383",
        "name": "Piscina municipal",
        "address": "T, C-37, 6, 43817 El Pont d'Armentera, Tarragona",
        "latitude": 41.38661831,
        "longitude": 1.36116074,
        "openHours": "11:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1386",
        "name": "Piscina municipal",
        "address": "C. Marcel·lí Domingo, 27",
        "latitude": 40.97243408,
        "longitude": 0.51584758,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1393",
        "name": "Piscina municipal de Planes del Rei",
        "address": "Av. Pratdip, s/n",
        "latitude": 41.02684625,
        "longitude": 0.90203425,
        "openHours": "11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1398",
        "name": "Parc de la Ciutat - Parc Puig i Valls",
        "address": "Av. Santiago Ramón y Cajal, 55, 43005 Tarragona",
        "latitude": 41.11753369,
        "longitude": 1.24231043,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1402",
        "name": "Llar de jubilats Vinyols",
        "address": "C. del Centre",
        "latitude": 41.11486883,
        "longitude": 1.04027383,
        "openHours": "dl. a dv. 17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1405",
        "name": "Vallsgenera",
        "address": "Ctra. del Pla, 37 A",
        "latitude": 41.28849451,
        "longitude": 1.25235594,
        "openHours": "Juliol: dl. a dv. 08:00 - 19:00 || Agost: dl. a dv. 08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1425",
        "name": "Centre esportiu municipal Campclar",
        "address": "Camí XXIII, 3, 43006 Tarragona",
        "latitude": 41.12095289,
        "longitude": 1.20699207,
        "openHours": "07:00 - 21:30",
        "hasWater": true
      },
      {
        "id": "1431",
        "name": "Ajuntament de Roquetes",
        "address": "Av. Diputació, s/n",
        "latitude": 40.81840757,
        "longitude": 0.50306486,
        "openHours": "09:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1434",
        "name": "Complex esportiu Win",
        "address": "Pl. 1 d'octubre, 14-15",
        "latitude": 40.81376625,
        "longitude": 0.51492685,
        "openHours": "08:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1441",
        "name": "Sala de ball",
        "address": "Av. La Vall s/n",
        "latitude": 41.24228245,
        "longitude": 0.94691614,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1443",
        "name": "Centre Polivalent de Miami-platja",
        "address": "C. Soria, 16",
        "latitude": 41.00401079,
        "longitude": 0.92807339,
        "openHours": "09:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1484",
        "name": "Casa de Cultura Blanca d'Anjou",
        "address": "C. de les Escoles, 12",
        "latitude": 40.99292831,
        "longitude": 0.92138963,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1485",
        "name": "Casal Ribetà",
        "address": "C. Pagès, 14",
        "latitude": 41.31770166,
        "longitude": 1.17781633,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1487",
        "name": "Ajuntament de la Morera de Montsant",
        "address": "Pl. del Priorat, 6",
        "latitude": 41.26498675,
        "longitude": 0.84187046,
        "openHours": "09:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1512",
        "name": "Casal d'entitats",
        "address": "C. Pompeu Fabra, 1",
        "latitude": 41.18072642,
        "longitude": 1.09801469,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1516",
        "name": "Piscina municipal",
        "address": "Ctra. de Cambrils, s/n",
        "latitude": 41.11714695,
        "longitude": 1.00841768,
        "openHours": "12:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1533",
        "name": "Casal Cívic i Comunitari Tarragona - Campclar",
        "address": "C. del Riu Llobregat, s/n -cantonada Riu Brugent-",
        "latitude": 41.1173761,
        "longitude": 1.2019704,
        "openHours": "dl., dt., dj. i dv. 15:00 - 21:00 | dc. 09:00 - 14:00 i 15:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1536",
        "name": "Parc del Castell",
        "address": "Pl. del Castell",
        "latitude": 41.15662199,
        "longitude": 0.87533054,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1538",
        "name": "Bar Restaurant Casal de Jubilats de Vandellòs",
        "address": "Ctra. Hospitalet-Mora, 39",
        "latitude": 41.02088841,
        "longitude": 0.83152201,
        "openHours": "08:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1545",
        "name": "Museu Gaudí - Oficina de Turisme",
        "address": "Pl. del Mercadal, 3, 43201 Reus, Tarragona",
        "latitude": 41.15534514,
        "longitude": 1.10831917,
        "openHours": "dl. a ds. 10:00 - 20:00 | dg. i festiu 10:00 - 14:00",
        "hasWater": true
      },
      {
        "id": "1554",
        "name": "Casal cultural de la Pobla de Massaluca",
        "address": "C. Nord, 2",
        "latitude": 41.18249286,
        "longitude": 0.35409167,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1557",
        "name": "Piscina d’Arbolí",
        "address": "Pl. de la font, s/n",
        "latitude": 41.2426434,
        "longitude": 0.9495395,
        "openHours": "NA",
        "hasWater": false
      },
      {
        "id": "1571",
        "name": "Parc Manel Albinyana",
        "address": "C. Tarragona",
        "latitude": 41.08375824,
        "longitude": 1.13546259,
        "openHours": "01:00 - 24:00",
        "hasWater": true
      },
      {
        "id": "1573",
        "name": "Centre cívic Sant Pere i Sant Pau",
        "address": "Camí Pont del Diable, s/n, 43007 Tarragona",
        "latitude": 41.14076165,
        "longitude": 1.24659037,
        "openHours": "08:00 - 15:00",
        "hasWater": true
      },
      {
        "id": "1576",
        "name": "Local cultural de Forès",
        "address": "C. Pla de la bassa, 21",
        "latitude": 41.49338564,
        "longitude": 1.23560438,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1584",
        "name": "Local de joves",
        "address": "C. de Baix, 1",
        "latitude": 41.1802996,
        "longitude": 0.56823366,
        "openHours": "Tarda",
        "hasWater": true
      },
      {
        "id": "1591",
        "name": "Piscina municipal",
        "address": "C. Pilats, 1",
        "latitude": 41.3169246,
        "longitude": 1.17975971,
        "openHours": "11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1595",
        "name": "Casal de joves de L'Aldea",
        "address": "Av. Francesc Robert Graupera, s/n",
        "latitude": 40.74497457,
        "longitude": 0.62132173,
        "openHours": "10:00 - 21:00",
        "hasWater": true
      },
      {
        "id": "1604",
        "name": "Plaça Neus Català i rentadors",
        "address": "C. Baix, 41",
        "latitude": 41.145098,
        "longitude": 0.818752,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1606",
        "name": "Casal municipal Sant Jordi d'Aldover",
        "address": "Av. Catalunya, s/n",
        "latitude": 40.88103883,
        "longitude": 0.49932268,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1612",
        "name": "Piscina municipal",
        "address": "C. del Corralot, s/n",
        "latitude": 41.13679054,
        "longitude": 0.98813643,
        "openHours": "12:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1613",
        "name": "Piscina CED",
        "address": "Av. del Canal",
        "latitude": 40.72494642,
        "longitude": 0.7257565,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1627",
        "name": "Plaça Pare Cirera",
        "address": "Pl. Pare Cirera",
        "latitude": 40.80908424,
        "longitude": 0.49524842,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1643",
        "name": "Passeig Misericòrdia",
        "address": "Pg. de Misericòrdia, 43205 Reus, Tarragona",
        "latitude": 41.14842638,
        "longitude": 1.10476266,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1645",
        "name": "Casal municipal de Joves",
        "address": "C. de Castellvell, 24, 43202 Reus, Tarragona",
        "latitude": 41.16679388,
        "longitude": 1.1021353,
        "openHours": "dl. a dv. 10:00 - 14:00 || Tancat del 12 al 16 d'agost",
        "hasWater": true
      },
      {
        "id": "1655",
        "name": "Local social Priorat",
        "address": "Av. Priorat",
        "latitude": 41.28530938,
        "longitude": 1.47242342,
        "openHours": "17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1668",
        "name": "Piscina municipal",
        "address": "Afores municipi, Part. ullastres, s/n",
        "latitude": 41.426463,
        "longitude": 1.203151,
        "openHours": "11:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1676",
        "name": "Parc de l'Amfiteatre Romà",
        "address": "C. Via William J. Bryant, 2, 43003 Tarragona",
        "latitude": 41.11532474,
        "longitude": 1.25825519,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1686",
        "name": "Casal Cívic i Comunitari El Vendrell",
        "address": "C. de l'U d'Octubre, 12-14 (antic C. del General Prim)",
        "latitude": 41.2233024,
        "longitude": 1.5317749,
        "openHours": "dl. a dv. 09:00 - 22:00",
        "hasWater": true
      },
      {
        "id": "1689",
        "name": "Piscina municipal",
        "address": "C. de Prat de la Riba, 1",
        "latitude": 41.39531004,
        "longitude": 1.09663901,
        "openHours": "12:00 - 20:00",
        "hasWater": false
      },
      {
        "id": "1695",
        "name": "Plaça Pompeu Fabra",
        "address": "Pl. Pompeu Fabra",
        "latitude": 41.28774159,
        "longitude": 1.24645444,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1700",
        "name": "Parc del Miracle",
        "address": "Pg. Maritim Rafael Casanova",
        "latitude": 41.1154047,
        "longitude": 1.25836723,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1705",
        "name": "Biblioteca municipal",
        "address": "C. Molins, 4",
        "latitude": 41.18171617,
        "longitude": 0.568401,
        "openHours": "16:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1713",
        "name": "Parc de Sant Antoni",
        "address": "Pg. St. Antoni, 26, 43003 Tarragona",
        "latitude": 41.11928743,
        "longitude": 1.26051539,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1719",
        "name": "Biblioteca municipal Mercè Rodoreda Els Pallaresos",
        "address": "C. Alt, 23",
        "latitude": 41.17590007,
        "longitude": 1.27223633,
        "openHours": "dl. a dj. 16:00 - 20:00 | dc. i dv. 09:00 - 13:00",
        "hasWater": false
      },
      {
        "id": "1736",
        "name": "Pont Lo Passador",
        "address": "Pont Lo Passador",
        "latitude": 40.71415675,
        "longitude": 0.71784204,
        "openHours": "Indefinit",
        "hasWater": false
      },
      {
        "id": "1740",
        "name": "Espai jove",
        "address": "C. Montserrat, 5-7",
        "latitude": 41.28060354,
        "longitude": 1.58087211,
        "openHours": "17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1742",
        "name": "Passeig del Canal",
        "address": "Pg. del Canal",
        "latitude": 40.81957066,
        "longitude": 0.50458031,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1749",
        "name": "Piscina municipal",
        "address": "Plana del Moli",
        "latitude": 41.34122395,
        "longitude": 1.36192448,
        "openHours": "12:00 - 19:00",
        "hasWater": false
      },
      {
        "id": "1757",
        "name": "Parc infantil Alentorn Ballester (barri del Bon Sol)",
        "address": "C. Alentorn Ballester, 7B",
        "latitude": 41.28584576,
        "longitude": 1.26894466,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1761",
        "name": "Casal Cívic i Comunitari Reus - la Rambla",
        "address": "C. de Riera d'Aragò, 11",
        "latitude": 41.15426,
        "longitude": 1.1079828,
        "openHours": "Juliol: dl. a dv. 09:00 - 21:00 | ds. i dg. 10:00 - 14:00 || Agost: dl. a dv. 11:00 - 19:00",
        "hasWater": true
      },
      {
        "id": "1762",
        "name": "Centre cívic Mestral",
        "address": "Av. de Barcelona, 6, 43206 Reus, Tarragona",
        "latitude": 41.16054434,
        "longitude": 1.09582151,
        "openHours": "dl. a dv. 08:00 - 22:01",
        "hasWater": true
      },
      {
        "id": "1768",
        "name": "Biblioteca Marcel·lí Domingo",
        "address": "C. de la Mercè, 6",
        "latitude": 40.81391187,
        "longitude": 0.52326344,
        "openHours": "dt. a ds. 10:00 - 13:30",
        "hasWater": false
      },
      {
        "id": "1774",
        "name": "Pavelló municipal",
        "address": "C. Sant Antoni, s/n",
        "latitude": 40.66997854,
        "longitude": 0.51959679,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1778",
        "name": "Local social La Miralba",
        "address": "C. Gladiol, s/n",
        "latitude": 41.26461197,
        "longitude": 1.49240948,
        "openHours": "17:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1781",
        "name": "Piscina municipal",
        "address": "C. Carrerada, s/n",
        "latitude": 41.185577,
        "longitude": 0.590914,
        "openHours": "11:00 - 20.00",
        "hasWater": true
      },
      {
        "id": "1783",
        "name": "Llar dels jubilats",
        "address": "C. Marquès de Tamarit, 1",
        "latitude": 41.16364277,
        "longitude": 0.70608343,
        "openHours": "Indefinit",
        "hasWater": true
      },
      {
        "id": "1784",
        "name": "Poliesportiu Josep Canadell i Veciana",
        "address": "C. Alcalde Marian Fonts, s/n, 43110 la Canonja",
        "latitude": 41.12298563,
        "longitude": 1.18152939,
        "openHours": "dl. a dv. 08:00 - 22:15 | ds. 09:00 - 20:00",
        "hasWater": true
      },
      {
        "id": "1786",
        "name": "Centre esportiu municipal Sant Salvador",
        "address": "C. Stadium, 43130 Sant Salvador, Tarragona",
        "latitude": 41.16301324,
        "longitude": 1.24368884,
        "openHours": "10:00 - 21:00",
        "hasWater": true
      }
    ]
  }
];

export function getSpainStateName(code: string, language: LanguageCode): string | undefined {
    const state = spainStates.find(s => s.code === code);
    return state?.names[language];
}

export function getSpainStatesSortedByLocale(language: LanguageCode): SpainState[] {
    return [...spainStates].sort((a, b) => a.names[language].localeCompare(b.names[language], language));
}

export function getSpainClimateShelters(language: LanguageCode): ClimateShelter[] {
    return spainStates.flatMap(state => state.shelters);
}

export function getSpainClimateSheltersSortedByLocale(language: LanguageCode): ClimateShelter[] {
    return getSpainClimateShelters(language).sort((a, b) => a.name.localeCompare(b.name, language));
}

export function getSpainStateByClimateShelterId(id: string): SpainState | undefined {
    return spainStates.find(state => state.shelters.some(shelter => shelter.id === id));
}

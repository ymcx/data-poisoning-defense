Tiivistelmä:

Tässä työssä syvennytään luokittelijamalleihin, mutta myös muihin luonnollisen kielen käsittelyn malleihin kohdistuviin yksinkertaisiin takaportti-hyökkäyksiin sekä niiden varalta kehitettyihin suojautumismenetelmiin.

Lisäksi hyökkäysmenetelmät rajataan ennen kaikkea kolmeen seuraavaan kategoriaan: merkkipohjaisiin-, sanapohjaisiin- ja lausepohjaisiin hyökkäyksiin. Vertailtaviksi puolustusmenetelmiksi valittiin kolme testiaikana toimivaa, kirjallisuudesta peräisin olevaa metodia: ONION {arXiv:2011.10369}, STRIP {arXiv:1902.06531} ja takaisinkäännöksen parafrasointi {arXiv:2105.12400}.

Tutkimuksessa todetaan, että edellämainituilla puolustusmenetelmillä ei kyetä saada aikaan kattavaa suojaa takaporttihyökkäyksiltä.


Johdanto:

Viimeisen kymmenen vuoden aikana tekoäly on kehittynyt huomattavaa vauhtia, erityisesti luonnollisen kielen käsittelyn (eng. NLP) puolella {arXiv:2504.07139 94}. Tekoälyn nopea kehittyminen on avannut uusia mahdollisuuksia sen hyödyntämiselle eri sektoreilla. Nykyään sitä käytetäänkin laajalti mm. terveydenhoidossa, finanssialalla, teollisuudessa ja vähittäismyynnissä {arXiv:2409.13059 m10}. 

Mallien kehitys juontaa pitkälti juurensa parametrimäärältään suurempien mallien kehittämiseen. Vaikka suuret mallit ovatkin osoittautuneet varsin hyödyllisiksi, vaatii niiden kouluttaminen sekä enemmän laskentatehoa, että myös suuremman määrän koulutusdataa {arXiv:2001.08361 3}. Alati kasvanut tarve datalle on johtanut tilanteeseen, jossa ei voida varta vasten luoda orgaanista dataa, mutta ei myöskään kerätä internetistä dataa ja varmistaa sen laatu manuaalisesti. Käytännössä mallin luoja joutuu sokeasti luottamaan datan oikeellisuuteen, oli kyseessä sitten valmis tietojoukko tai itse kaavittu sellainen.

Datan kerääminen on ongelmallista, sillä se avaa mahdollisuuden kolmansille osapuolille saada opetusdataan lisättyä omaa, mielivaltaisesti luotua dataa. Pahentaakseen asioita entisestään, mallien onnistunut myrkyttäminen vaatii tutkimusten mukaan staattisen määrän myrkytettyjä havaintoja {arXiv:2510.07192 8,9}. Näin ollen mallien haavoittuvuus on itse asiassa suoraan verrannollinen sen kokoon {arXiv:2510.07192 8,9}. Kaiken lisäksi mallien hienosäätö puhtaalla datalla ei välttämättä kykene poistamaan haavoittuvuutta, päin vastoin haavoittuvuus voi periytyä alajuoksuun mentäessä malleilta toisille {https://aclanthology.org/2023.tacl-1.91.pdf 1611}.

Myrkytyshyökkäyksille on kehitetty suojautumismenetelmiä, mutta toistaiseksi niiden toimivuudesta on ollut varsin heikkoa näyttöä {2409.03274 2}. Tämän vuoksi uusien puolustusmetodien kehittäminen ja vanhojen tutkiminen on nyt ajankohtaisempaa, kuin koskaan aikaisemmin.

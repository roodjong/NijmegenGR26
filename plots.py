#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Mar 20 09:59:55 2026

@author: nowa
"""

import contextily as ctx
import geopandas as gpd
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

LIJST = "13"
LIJSTNAAM = "Revolutionair Socialistische Partij"
VOLGNR = 0
KANDIDAAT = "Totaal"

STEMBUROS = {
    "Stembureau Wijkcentrum 't Oude Weeshuis": [
        51.84880261390957,
        5.860275459827645,
    ],
    "Stembureau Stadhuis": [51.846720053183496, 5.866028706804212],
    "Stembureau Stadswinkel": [51.84544373735733, 5.867327731562307],
    "Stembureau Concertgebouw De Vereeniging": [
        51.841409632288936,
        5.861246427930985,
    ],
    "Stembureau JongerenStip": [51.84451546736353, 5.858403799095316],
    "Stembureau Zelfregiecentrum Nijmegen": [
        51.84553578706425,
        5.872035626079832,
    ],
    "Stembureau Wijkcentrum Burghardt": [51.83969547729805, 5.855850226079501],
    "Stembureau Sporthal Bottendaal": [51.838179212996536, 5.85695241787536],
    "Stembureau Parochiehuis Antonius van Paduakerk": [
        51.83770578784237,
        5.8649699263329715,
    ],
    "Stembureau Oud Burgeren Gasthuis": [51.83373850002987, 5.865957174227698],
    "Stembureau H. Dominicuskerk": [51.83002136683888, 5.868985168407087],
    "Stembureau Antonius van Paduakerk": [
        51.837938422458116,
        5.865854139571635,
    ],
    "Stembureau Wijkcentrum Daalsehof": [
        51.841427688606856,
        5.8723140972436765,
    ],
    "Stembureau Hobbycentrum": [51.82957195909012, 5.843767368407009],
    "Stembureau Wijkcentrum Ark van Oost": [
        51.83195677393778,
        5.88648616840715,
    ],
    "Stembureau Doornroosje": [51.844430278631, 5.854127397243877],
    "Stembureau School De Sterredans": [51.83997698601832, 5.886353834973103],
    "Stembureau Logegebouw": [51.835973937376345, 5.882544183751124],
    "Stembureau Sportfondsen Erica Terpstrabad": [
        51.83073284724349,
        5.888292097243014,
    ],
    "Stembureau De Waalboog - locatie Joachim en Anna": [
        51.82594203663999,
        5.879592768406851,
    ],
    "Stembureau Voorzieningenhart 't Hert": [
        51.83322576151159,
        5.84908963957135,
    ],
    "Stembureau Wijkcentrum De Klokketoren": [
        51.83013821473267,
        5.835460008883811,
    ],
    "Stembureau Maranathakerk": [51.82612700526065, 5.847933053063166],
    "Stembureau ROC Nijmegen Marterstraat": [
        51.82882706084447,
        5.851833083750684,
    ],
    "Stembureau CWZ": [51.81809310390816, 5.829823926078183],
    "Stembureau De Blikvanger": [51.81781081898462, 5.840526926078139],
    "Stembureau Café Piet Huisman": [51.82272994932159, 5.851213912586227],
    "Stembureau Turks Cultureel Centrum": [
        51.81533672056231,
        5.849806354913943,
    ],
    "Stembureau Hennes Automobielen BV": [
        51.813040032226134,
        5.839542839570097,
    ],
    "Stembureau Wijkcentrum De Schakel": [
        51.80995103859028,
        5.845544383749525,
    ],
    "Stembureau Ontmoetingscentrum De Toermalijn": [
        51.810212604971255,
        5.820782168405872,
    ],
    "Stembureau Wijkcentrum Hatert": [51.80539553775759, 5.827174239569628],
    "Stembureau Restaurant bij de Buren": [
        51.80857877497124,
        5.835733812585369,
    ],
    "Stembureau Woonzorgcentrum Boszicht": [
        51.81281846440788,
        5.858906624226447,
    ],
    "Stembureau Aqua Viva": [51.812231501836614, 5.866808954913728],
    "Stembureau Wijkcentrum De Biezantijn": [
        51.84847363152486,
        5.842602339572252,
    ],
    "Stembureau Wijkcentrum Titus Brandsma": [
        51.84310165795133,
        5.844796524228266,
    ],
    "Stembureau Wooncomplex Insulinde": [51.84271888548774, 5.836899370259265],
    "Stembureau Wijkcentrum Villa Nova": [
        51.836959418595235,
        5.844759224227895,
    ],
    "Stembureau Sint-Jozefklooster": [51.838545404385926, 5.824326380048386],
    "Stembureau Wijkcentrum De Heseweide": [
        51.83514482385103,
        5.827324683751061,
    ],
    "Stembureau Brede School De Zonnewende": [
        51.834131719364834,
        5.832669773961624,
    ],
    "Stembureau GVO de Klup": [51.831839412729494, 5.8341995818994],
    "Stembureau Sportfondsen Nijmegen-West": [
        51.8383518050607,
        5.828122841423103,
    ],
    "Stembureau Wijkcentrum De Schalmei": [
        51.83099440201219,
        5.812821054914882,
    ],
    "Stembureau De Waalboog - locatie De Honinghoeve": [
        51.8322386828825,
        5.813684683750867,
    ],
    "Stembureau Gymzaal Tolhuis": [51.81844980722745, 5.789350329248838],
    "Stembureau Bibliotheek Zwanenveld": [
        51.82396795328055,
        5.797812939570764,
    ],
    "Stembureau Zorgcentrum Huize Rosa": [51.83348112115492, 5.8220488990946],
    "Stembureau Ontmoetingsruimte Leuvensehof": [
        51.81805758620644,
        5.808744354914072,
    ],
    "Stembureau Stichting Anour Madrasati": [
        51.80845770600392,
        5.797330510733933,
    ],
    "Stembureau Wijkcentrum Dukenburg": [
        51.812006701306764,
        5.801190354913745,
    ],
    "Stembureau Fy-fit Fysiotherapie Nijmegen": [
        51.813508331261296,
        5.8102131395701475,
    ],
    "Stembureau Lindenberg Aldenhof": [51.805945509279866, 5.798155326077426],
    "Stembureau Wijkcentrum De Turf": [51.8099692384539, 5.809808770257295],
    "Stembureau Basisschool De Spil Weezenhof": [
        51.801547991605574,
        5.80599690179487,
    ],
    "Stembureau De Dageraad": [51.804556474164585, 5.81066946840554],
    "Stembureau Jongerencentrum De Sprok": [
        51.838995962444045,
        5.784824739571693,
    ],
    "Stembureau Sporthal De Horstacker": [51.8337988033653, 5.792689435336289],
    "Stembureau Sportzaal Gildekamp": [51.83139355479992, 5.8001919702585765],
    "Stembureau Agneskerk Lindenholt": [51.83037520000556, 5.800564856766264],
    "Stembureau Basisschool De Wingerd": [
        51.83289746165651,
        5.778716454914991,
    ],
    "Stembureau Wijkcentrum De Brack": [51.831616862221715, 5.780865139571252],
    "Stembureau Wijkcentrum De Klif": [51.87716383589436, 5.84382065491765],
    "Stembureau Basisschool De Geldershof": [
        51.86380594966433,
        5.865324354916894,
    ],
    "Stembureau Voorzieningenhart De Ster": [
        51.87088758861701,
        5.8687117972454965,
    ],
    "Stembureau Sportzaal De Spil": [51.863393097249315, 5.864722699096437],
    "Stembureau Woongemeenschap Eikpunt": [
        51.865210096981976,
        5.876764924229598,
    ],
    "Stembureau Radboudumc": [51.823661428380476, 5.861413639570756],
    "Stembureau Kindcentrum De Verwondering": [
        51.87128737535532,
        5.862973268202051,
    ],
    "Stembureau Sportzaal De Zwaluw": [51.8455665122609, 5.8471090260798375],
    "Stembureau Gymzaal de Grote Boel": [51.88075637803006, 5.850539354917885],
    "Stembureau ROC Nijmegen Campusbaan": [
        51.8411954029591,
        5.852264324228177,
    ],
    "Stembureau HAN Nijmegen": [51.826057243444914, 5.865971983750485],
    "Stembureau Waalhalla": [51.85670920990208, 5.839474426080511],
    "Stembureau Garage Frank Pluym": [51.88382448631865, 5.843147910738484],
    "Stembureau Sportzaal Hatert": [51.80603187527004, 5.8270757125852075],
    "Stembureau Sporthal de Boog": [51.86536452287217, 5.850756370260629],
    "Stembureau Living-Inn": [51.81674709815426, 5.816214368406269],
    "Stembureau De Refter": [51.819165363675424, 5.8655643125860175],
    "Stembureau Citadel College Locatie Dijkstraat": [
        51.86934876855055,
        5.856878183753131,
    ],
    "Stembureau Theater Het Badhuis": [51.83724063041623, 5.8766410549152654],
    "Stembureau Griffioen": [51.846371551586024, 5.842413254915808],
}

fig = plt.figure(figsize=(20, 20), dpi=100)
ax = fig.add_subplot(111)

data = pd.read_csv("osv4-3_telling_GR26_nijmegen.csv", sep=";", skiprows=5)
data.loc[:, ["Lijstnummer", "Aanduiding"]] = data.loc[
    :, ["Lijstnummer", "Aanduiding"]
].ffill()
data.loc[:, ["Volgnummer"]] = data.loc[:, ["Volgnummer"]].fillna(0)
data.loc[:, ["Naam kandidaat"]] = data.loc[:, ["Naam kandidaat"]].fillna(
    "Totaal"
)
data.set_index(
    ["Lijstnummer", "Aanduiding", "Volgnummer", "Naam kandidaat"], inplace=True
)

wijken = gpd.read_file(
    "GEO_IND_WIJKEN/GEO_IND_WIJKENPolygon.shp", label="WIJKNAAM"
)

wijken.to_crs(epsg=3857, inplace=True)

wijken.plot(
    ax=ax, column="WIJKNAAM", facecolor="none", edgecolor="grey", linewidth=2
)

stdf = pd.DataFrame(STEMBUROS).transpose()
stgdf = gpd.GeoDataFrame(
    stdf, geometry=gpd.points_from_xy(stdf[1], stdf[0]), crs="EPSG:4326"
)

stemmen = np.zeros(len(STEMBUROS))
geldige_biljetten = np.zeros(len(STEMBUROS))

for element, buro in enumerate(stgdf.index):
    # Sometimes there's more then one at a single location
    for index in range(0, 2):
        index_str = ""
        if index:
            index_str = f" {index}"
        try:
            geldige_biljetten[element] += int(
                data.loc[
                    ("Postcode", "geldige stembiljetten", 0, "Totaal"),
                    buro + index_str,
                ]
            )
            stemmen[element] += int(
                data.loc[
                    (LIJST, LIJSTNAAM, VOLGNR, KANDIDAAT),
                    buro + index_str,
                ]
            )
        except KeyError:
            continue

stgdf["stemmen"] = stemmen
stgdf["geldige biljetten"] = geldige_biljetten
stgdf["stemmen procent"] = stgdf["stemmen"] / stgdf["geldige biljetten"] * 100

stgdf.to_crs(epsg=3857, inplace=True)
stgdf.loc[stgdf["stemmen"] == 0].plot(
    ax=ax, marker="o", color="blue", markersize=5
)

joined = gpd.sjoin(stgdf, wijken, how="left", predicate="within")
wijken = pd.merge(
    wijken,
    joined.groupby("WIJKNAAM").aggregate(
        {"stemmen": "sum", "geldige biljetten": "sum"}
    ),
    left_on="WIJKNAAM",
    right_index=True,
)
wijken["stemmen procent"] = (
    wijken["stemmen"] / wijken["geldige biljetten"] * 100
)

wijken.plot(ax=ax, column=wijken["stemmen procent"], alpha=0.33, legend=True)

stgdf.plot(
    ax=ax,
    marker="o",
    color="red",
    markersize=stgdf["stemmen procent"] * 50,
)

for s, g in zip(stgdf["stemmen procent"], stgdf["geometry"]):
    xy = g.coords[0]
    ax.text(xy[0], xy[1], f"{s:.2f}", fontweight="bold")

ctx.add_basemap(ax)

stgdf.sort_values(by="stemmen procent").to_csv("out.csv")

fig.tight_layout()
plt.show()
fig.savefig("out.png")

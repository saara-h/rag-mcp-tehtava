"""MCP-palvelin, joka hakee tietoa docs/-kansion dokumenteista.

MCP-client (esim. OpenCode) käynnistää tämän ohjelman itse, kun se on
määritelty tiedostossa opencode.json. Testaa palvelinta MCP Inspectorilla:

    ./run.sh inspector

Tehtävässä muokataan kohtia, jotka on merkitty MUOKKAA tai TEHTÄVÄ.
"""

from mcp.server.fastmcp import FastMCP

from yhteinen import hae_kokoelma

mcp = FastMCP("dokumentit")
col = hae_kokoelma()

# MUOKKAA: kokeile toista arvoa (esim. 1 tai 6) ja kerro raportissa, mitä muuttui.
HAKUTULOKSIA = 6


@mcp.tool()
def hae_dokumenteista(kysymys: str) -> list[dict]:
    # MUOKKAA: kirjoita alla oleva kuvaus uudelleen omalle aiheellesi.
    # Kielimalli lukee tämän kuvauksen ja päättää sen perusteella,
    # milloin työkalua kannattaa käyttää.
    """Hakee tietoa lentokoneessa kuljetettavien esineiden ja aineiden
    rajoituksista. Dokumentit käsittelevät nesteitä, litiumakkuja,
    varavirtalähteitä, elektronisia laitteita, lääkkeitä, aerosoleja,
    alkoholijuomia sekä vaarallisia esineitä ja aineita.

    Käytä tätä työkalua, kun käyttäjä kysyy, mitä esineitä tai aineita
    saa kuljettaa lentokoneen käsimatkatavaroissa tai ruumaan
    menevissä matkatavaroissa ja millaisia rajoituksia niihin liittyy.

    Palauttaa kysymykseen liittyvät tekstikohdat ja niiden lähdetiedostot.
    """
    r = col.query(query_texts=[kysymys], n_results=HAKUTULOKSIA)
    return [
        {"teksti": teksti, "lähde": meta["source"], "etäisyys": round(etaisyys, 3)}
        for teksti, meta, etaisyys in zip(
            r["documents"][0], r["metadatas"][0], r["distances"][0]
        )
    ]


# TEHTÄVÄ: toteuta työkalu, joka palauttaa listan dokumenttien nimistä.

@mcp.tool()
def listaa_dokumentit() -> list[str]:
    """Palauttaa dokumenttien nimet aakkosjärjestyksessä."""

    tulokset = col.get(include=["metadatas"])

    nimet = set()

    for metadata in tulokset["metadatas"]:
        nimet.add(metadata["source"])

    return sorted(nimet)


if __name__ == "__main__":
    mcp.run()

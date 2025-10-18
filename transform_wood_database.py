import os
import re
from pprint import pprint

import numpy as np
import pandas as pd
from bs4 import BeautifulSoup


def parse_youngs_modulus(soup):
    for link in soup.find_all("a"):
        href = link.get("href")
        if href == "https://www.wood-database.com/wood-articles/modulus-of-elasticity/":
            if re.findall(r"Elastic Modulus:\s+No data available", link.parent.text):
                print("Elastic Modulus: No data available")
                return np.nan
            if "Elastic Modulus: No data available" in link.parent.parent.text:
                print("Elastic Modulus: No data available")
                return np.nan
            results = re.findall(r"\((.+) GPa\)", link.parent.text)
            if results:
                # Euro typing conventions
                if "," in results[0]:
                    return float(results[0].replace(",", "."))
                return float(results[0])
            if "No data available" in link.parent.text:
                print(link.parent.text)
                return np.nan
            results = re.findall(r"\((.+) GPa\)", link.parent.parent.text)
            if results:
                return float(results[0])
            # Some results listed in MPa
            results = re.findall(r"\((.+) MPa\)", link.parent.parent.text)
            if results:
                gpas = float(str(float(results[0]) / 1000.0))
                return gpas
            if "No data available" in link.parent.parent.text:
                print(link.parent.parent.text)
                return np.nan
                
            print(f"Couldn't find YM in:\n {link.parent.parent.text}")
            raise Exception("Couldn't find YM")

    print("No YM link")
    return np.nan


def parse_density(soup):
    for link in soup.find_all("a"):
        href = link.get("href")
        if href == "https://www.wood-database.com/wood-articles/average-dried-weight/":
            search_txt = link.parent.parent.text
            found = re.findall(r"Average Dried.*\((.+)\s+kg/m3\)",
                                         link.parent.parent.text.replace(",", ""))
            if found:
                if "to" in found[0]:
                    toks = found[0].split(" to ")
                    return [float(toks[0]), float(toks[1])]
                return [float(found[0])]
            search_txt = link.parent.parent.parent.txt
            found = re.findall(r"Average Dried.*\((.+)\s+kg/m3\)",
                                 link.parent.parent.text.replace(",", ""))
            if found:
                if " to " in found:
                    toks = found.split(" to ")
                    return [float(toks[0]), float(toks[1])]
                return [float(toks[0])]
            print(f"Couldn't find density in {link.parent.parent.text}")
            raise Exception("Couldn't find density")

    return []


def parse_sustainability(wood, soup):
    """
    0 = special luthiery problem
    1 = cites I / critically endangered
    2 = cites II / endangered
    3 = cites III / threatened
    4 = near threatened, conservation dependent
    5 = no info
    6 = least concern
    """

    for link in soup.find_all("a"):
        href = link.get("href")
        if href == "https://www.wood-database.com/wood-articles/restricted-and-endangered-wood-species/":
            txt = link.parent.text
            if "Brazilian rosewood" in txt: # a special case
                return 0
            if "cuban-mahogany" == wood:
                return 0
            if "linked to continuing human-rights violations and oppression" in txt:
                return 0
            if " in CITES Appendix I " in txt:
                return 1
            if " in CITES Appendix II " in txt or " on CITES appendix II " in txt:
                return 2
            if " is now listed on CITES Appendix II " in txt:
                return 2
            if "is listed in the CITES Appendix II" in txt:
                return 2
            if "now listed as an endangered species" in txt:
                return 2
            if "historically exploited" in txt:
                return 2
            if " is reported by the IUCN as being endangered" in txt:
                return 2
            if " is reported as endangered by the IUCN" in txt:
                return 2
            if wood in ["mountain-hemlock"]:
                return 2
            if " is in CITES Appendix III" in txt:
                return 3
            if txt == "Restricted and Endangered Wood Species":
                return 3
            if "is on the IUCN Red List" in txt or " are on the IUCN Red List" in txt:
                return 3
            if "are on the IUCN Red List" in txt:
                return 3
            if "endangered species—in part" in txt:
                return 3
            if wood in ["east-indian-rosewood"]:
                return 4
            if "near threatened" in txt:
                return 4
            if "conservation dependent" in txt:
                return 4
            if "not listed in the CITES Appendices or on the IUCN Red List" in txt:
                return 5
            if "data deficient" in txt:
                return 5
            if " of least concern" in txt:
                return 6
            if "plantation-growth lumber" in txt:
                return 6
            else:
                print(txt)
                raise Exception("Couldn't evaluate endangeredness")

            


if __name__ == "__main__":

    # Gather Young's modulus and density data from the scraped html
    Y = dict()
    rho = dict()
    sustainability = dict()
    woods = []
    for html_file in sorted([f for f in os.listdir(os.getcwd())
                             if f.endswith(".html")]):

        # Skip guide pages
        if html_file.startswith("wood-filter-page-source"):
            continue
        if html_file.startswith("wood-finder"):
            continue

        # Parse html
        with open(html_file, "r") as handle:
            src = handle.read()
        wood = html_file.split(".")[0]
        soup = BeautifulSoup(src, "html.parser")
        print(wood)

        # There's a range quoted for bamboo alone (?)
        if wood == "bamboo":
            this_Y = 19.0
        else:
            this_Y = parse_youngs_modulus(soup)
        print(this_Y)

        # Several woods have a range of density quoted
        densities = parse_density(soup)
        print(densities)
        if len(densities) == 2:
            alias = wood + " (light)"
            rho[alias] = densities[0]
            woods.append(alias)
            Y[alias] = this_Y
            print(f"{alias} --- rho={rho[alias]}, Y={Y[alias]}")
            
            alias = wood + " (heavy)"
            rho[alias] = densities[1]
            woods.append(alias)
            Y[alias] = this_Y
            print(f"{alias} --- rho={rho[alias]}, Y={Y[alias]}")
        elif len(densities) == 1:
            rho[wood] = densities[0]
            woods.append(wood)
            Y[wood] = this_Y
            print(f"{wood} --- rho={rho[wood]}, Y={Y[wood]}")

        # Sustainability
        sustainability[wood] = parse_sustainability(wood, soup)
        print(sustainability[wood])

    # Compose a DataFrame, write csv
    df = pd.DataFrame(
        [dict(wood=wood,
              Y_GPa=Y.get(wood, np.nan),
              rho_kgpm3=rho.get(wood, np.nan),
              sustainability=sustainability.get(wood, ""))
         for wood in woods],
        columns=["wood",
                 "Y_GPa",
                 "rho_kgpm3",
                 "sustainability"])
    df["c_mps"] = np.sqrt(df["Y_GPa"]*1e9 / df["rho_kgpm3"])
        
    pd.set_option('display.max_rows', None)
    df.dropna(inplace=True)
    df.sort_values(by="sustainability", inplace=True)
    pd.set_option('display.max_rows', None)
    print(df)
    df.to_csv("woods.csv")
    

import os
import requests
import re
import time


if __name__ == "__main__":
    # This is hand-copied javascript-generated source from
    # https://www.wood-database.com/wood-filter/
    # which contains links to every wood in their database.
    with open("wood-filter-page-source.html", "r") as handle:
        src = handle.read()

    # Gather the page sources for each wood (politely)
    current_files = os.listdir(os.getcwd())
    links = set(re.findall(r"https://www.wood-database.com/\S+/", src))
    woods = []
    for link in sorted(links):
        print(link)
        wood = link.split("/")[-2]
        file_name = wood + ".html"
        woods.append(wood)
        if file_name not in current_files:
            print(f"Downloading {wood} data from {link}")
            with open(file_name, "w") as handle:
                handle.write(requests.get(link).content.decode("utf-8"))
            time.sleep(3)

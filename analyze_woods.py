import numpy as np
import pandas as pd
from bokeh.plotting import figure, show
from bokeh.models import ColumnDataSource

BIG_STAR = 15
SMALL_CIRCLE = 10


if __name__ == "__main__":
    df = pd.read_csv("wood_database/woods.csv")
 
    # Designate some known wood uses for back, sides, fretboard, tops
    BS_WOODS = [
        "maple", "rosewood", "honduran-mahogany", "sapele",
        "walnut", "ebony", "koa",
        "cherry", "bubinga", "pau-ferro", "cocobolo",
        "wenge", "ovangkol",
        "teak", #"alder"
    ]
    df["bsf_wood"] = df.apply(
        lambda row: any(descriptor in row["wood"]
                        for descriptor in BS_WOODS),
        axis=1)
    df["top_wood"] = df.apply(
        lambda row: (
            "spruce" in row["wood"] or
            "cedar" in row["wood"] or
            "redwood" in row["wood"]),
        axis=1)

    # Prepare a plot
    TOOLTIPS = [
        ("index", "$index"),
        ("wood", "@wood"),
        ("Y (Gpa)", "@Y_GPa"),
        ("density (kg/m^3", "@rho_kgpm3"),
        ("c (m/s)", "@c_mps"),
        ("use?", "@use"),
        ("sustainability", "@sustainability")
    ]    
    p = figure(width=2400, height=1200,
               tooltips=TOOLTIPS,
               tools="pan,wheel_zoom,box_zoom,reset")
    source = ColumnDataSource(df)

    # Annotate brazilian rosewood and its speed of sound
    for i, row in df.iterrows():
        if row["wood"] == "brazilian-rosewood":
            brazilian_c = row["c_mps"]
            p.scatter(row["rho_kgpm3"],
                      row["Y_GPa"],
                      size=100,
                      color="black",
                      fill_alpha=0,
                      legend_label="brazilian-like?")
            break
    xs = np.linspace(0,
                     df["rho_kgpm3"].max(),
                     num=1000)
    ys = (brazilian_c**2)/1e9 * xs
    p.line(xs, ys, line_width=1,
           legend_label="brazilian rosewood's speed of sound^2")

    # size of glyph
    df["glyph_size"] = df.apply(
        lambda row : (BIG_STAR if row["sustainability"] == 0 else
                      SMALL_CIRCLE if row["bsf_wood"] or row["top_wood"] else
                      5),
        axis=1)

    # colors
    df["color"] = df.apply(
        lambda row: ("burlywood" if row["top_wood"] else
                     "brown" if row["bsf_wood"] else
                     "red" if row["sustainability"] <= 2 else
                     "orange" if row["sustainability"] <= 4 else
                     "grey"),
        axis=1)

    # labels
    df["used"] = df["bsf_wood"] | df["top_wood"]
    df["use"] = df.apply(
        lambda row: (
            "back/sides/frets" if row["bsf_wood"] else
            "tops" if row["top_wood"] else
            "other"),
        axis=1)
    df["label"] = df.apply(
        lambda row: (
            "unsustainable AND widely used" if (
                row["used"] and row["sustainability"] <= 4) else
            "sustainable back/sides/fretboards" if (
                row["bsf_wood"] and row["sustainability"] > 4) else
            "sustainable top wood" if (
                row["top_wood"] and row["sustainability"] > 4) else
            "endangered" if (
                row["sustainability"] <= 2) else
            "threatened" if (
                row["sustainability"] <= 4) else
            "other candidates"),
        axis=1)
    
    # glyph selection
    df["marker"] = df.apply(
        lambda row : (
            "star" if row["label"] == "unsustainable AND widely used" else
            "square_x" if row["label"] == "sustainable back/sides/fretboards" else
            "circle_x" if row["label"] == "sustainable top wood" else
            "x" if row["label"] in ["endangered", "threatened"] else
            "diamond"),
        axis=1)

    # Scatter plot partitions by label
    wood_dots = []
    pd.set_option('display.max_rows', None)
    for label in set(df["label"]):
        print(f"{label}:")
        print(df[df["label"] == label])
        source = ColumnDataSource(df[df["label"] == label])
        dots = p.scatter(x="rho_kgpm3",
                         y="Y_GPa",
                         size="glyph_size",
                         color="color",
                         marker="marker",
                         legend_label=label,
                         source=source)
        wood_dots.append(dots)
              
    # TODO use sustainaiblity and usedness to ascertain usefuless metric?

    
    p.hover.renderers = wood_dots
    p.title.text = "Young's modulus vs density for common woods"
    p.xaxis.axis_label = "\u03C1" + " (kg/m^3)"
    p.yaxis.axis_label = "Y (GPa)"
    p.legend.click_policy="hide"
    
    show(p)

### Sustainable Instrument Woods
Musical instrument manufacturing has a long and difficult history of exploiting rare timber at an unsustainable rate. This project is an attempt to characterize the important physical properties of these woods and more sustainable/available woods to identify substitute species that luthiers can choose in lieu of these expensive/threatened woods, with a particular emphasis on acoustic guitar construction.

Most acoustic guitars are constructed with a heavier, harder wood for the back and sides (usually rosewood or mahogany), then a softer springy wood (usually spruce, sometimes cedar or redwood) for the top. Most of the sound is produced by vibrations of the top pumping air out of the sound hole, but an experienced guitar collector knows that the choice of back and sides' wood has a huge effect on the sound of the instrument. For example, a Martin D-18 and Martin D-28 have identical dimensions and top woods but the mahogany in the D-18 results in a more "bright" or "direct" sound, while the rosewood in the D-28 causes deeper bass and a more "shimmering" treble response. Luthiers have experimented with varieties of these woods from all over the world, and many other woods for backs and sides.

The most exclusive, most rare, and arguably most amazing sounding variety of rosewood is Brazilian rosewood. It grows in the savannah areas of Brazil, not the Amazon, and most of it was harvested hundreds of years ago for furniture manufacturing and repurposed multiple times before making it into modern instruments. This wood was historically over-exploited, and there are no modern plantations creating industrial quantities like the case of Indian rosewood. Indian rosewood is the usual substitute that luthiers choose, including the Martin guitar company since about 1967, but is generally considered not quite as great as Brazilian, sonically. Mahogany has generally been regarded as a less expensive substitute for rosewood (preferred by many musicians) but even these woods are threatened now due to over harvesting.

#### Some physics
The search for substitutes should begin with identifying woods with physical properties (starting with density $\rho$) that would suggest they "sound like" Brazilian rosewood or Honduran mahogany without the conservation issues. The dynamics of the vibrating wood are characterized by the $2+1$-dimensional wave equation,
$$
\displaystyle\nabla^2 u - c^2\frac{\partial^2 u}{\partial t^2} = 0
$$
where $u(x, y, t)$ is the distance the vibration deforms a panel of wood perpendicular to its resting shape at time $t$, and $c$ is the speed of sound *in the wood*. This speed is not directly measured or known for most woods, but it's related to a constant called the Young's modulus (Y) which is the ratio of tensile stress to tensile strain in the linear elasticity region by
$$
c=\sqrt{\frac{Y}{\rho}}
$$
and this number is reported for a wide variety of woods.

Thankfully, there's a fantastic database of this information at https://www.wood-database.com (many thanks and kudos to that team for their excellent work!). After collecting their fact sheets for ~500 woods, it was possible to extract the information therein, transform the verbal descriptions into a consistent numerical scheme, and load it into a database. Using a data visualization library (bokeh) it's possible to plot the dynamical variables annotated by conservation status to begin identifying musical wood substitutes. The included html file is an interactive data visualization of these woods, their dynamical properties, and their conservation status.

It's handy to use the CITES appendices and the IUCN Red List to develop a metric of how threatened or endgangered these species are. The wood database has this information, but some species are marked as data deficient or just not listed. The combined metric roughly extends the CITES appendix numbering scheme to include the IUCN Red List, woods described as conservavtion-dependent, data-deficient, or of least concern.

#### Results
After plotting the density vs Youngs modulus of these woods, some observations:
![alt text](screenshot.png "")
Brazilian rosewood, Honduran mahogany, and English walnut have fairly similar speed of sound (which is constant along the plotted line); this might account for manufacturers being able to produce guitars with these very different woods with the same dimensions, and getting good results.

Persimmon wood has nearly identical linear elastic dynamics (in the sense of density and Young's modulus) to Brazilian rosewood, and according to this analysis is the leading candidate for a substitute. (It's so close, you have to zoom in on the plot to see both) This author doesn't know of another analysis uncovering such a connection, but some independent luthiers have experimented with persimmon wood. Apparently it is difficult to find sufficiently large pieces, but not impossible. (One amateur luthier remarked "The sound was good: this stuff is in the 'rosewood' class for tone IMO. If I was playing a gig is one of those places where they put up chicken wire between you and the audience, this is the guitar I'd want to be playing. ")

There aren't many woods in the Brazilian rosewood region of the plot, and the other nearby candidates include dogwood and serviceberry, which are more shrub-like and don't produce appropriate grain shapes. It's apparent from the sparseness of the plot why there aren't many obvious substitutes.

Indian Rosewood is more dense and less springy than Brazilian; ovangkol might be a better choice in this sense, but its speed of sound is much higher than Brazilian and might require a different design.
The most desirable spruce variants (Engelmann, European, Sitka) for tops are near the upper-left of the scatterplot. This makes sense: maximum vibration/bounce, minimum weight.

This author is newly curious to try a Cocobolo guitar. This wood's density and stiffness are so extreme, Brazilian rosewood looks like a middle ground between it and mahogany. There aren't many sustainable candidates on the far upper right of the plot.

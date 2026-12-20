# sample-restaurant — sales sample, not part of the site

This folder is a demo page we send to restaurant prospects. It is not part of the
tech site: it is not linked from any navigation, not listed in any sitemap, and
the build does not touch it. The build only writes the files it generates, so a
rebuild cannot remove or overwrite anything in here.

Live at: https://ayoub-bnmr.github.io/sample-restaurant/

Files are referenced by bare filename from index.html, so they must keep these
exact names in this folder: index.html, room.jpg, tagine-olives.jpg, tagine.jpg.

Every call to action on the page is deliberately non-clickable and labelled as a
sample: there is no wa.me link, no phone number, no map embed and no external
request of any kind. Prices are in dollars and the address is generic on purpose,
because the page goes to prospects in several countries.

Photos are from Wikimedia Commons under CC BY-SA, credited on the page. Replace
them with the client's own photos before a real deployment.

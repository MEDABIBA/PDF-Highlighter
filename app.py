import pymupdf

pages = pymupdf.open("example.pdf")

words = ["lorem", "ipsum"]

for page in pages:
    for word in words:
        res = page.search_for(word)
        for highlight in res:
            page.add_highlight_annot(highlight)

pages.save("highlighted.pdf")
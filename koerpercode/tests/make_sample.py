# Erfundene Testdaten im MyHeritage-Format, keine echte Person.
rows = [("rs4988235","2","136608646","GG"),("rs762551","15","75041917","AC"),
        ("rs1801133","1","11856378","CT"),("rs10455872","6","161010118","AG"),
        ("rs429358","19","45411941","CT"),("rs1815739","11","66328095","CT"),
        ("rs1799945","6","26091179","CC")]  # rs1800562 fehlt absichtlich
with open("tests/sample_myheritage.csv","w") as f:
    f.write("##MyHeritage test sample (fictional)\n# Build 37\nRSID,CHROMOSOME,POSITION,RESULT\n")
    for r in rows: f.write('"%s","%s","%s","%s"\n' % r)

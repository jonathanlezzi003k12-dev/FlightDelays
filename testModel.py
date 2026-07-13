from model.model import Model as md
N=5
c=md()
#d=c.returnNodi(N)
#archiPesati=c.returnArchiPesati()
c.loadgraph(N)
#print (len(c.returnArchiPesati()))
print(len(c.returnNodi()))
#print(len(c.vicini()))


def prova_lettura(filename):
    f = open(filename)
    con_readlines = f.readlines()
    print("\n readlines")
    print(con_readlines)
    f.close()
    
    f = open(filename)
    con_readline = f.readline()
    print("\n readline")
    print(con_readline)
    f.close()

    f = open(filename)
    con_read = f.read()
    print("\n read")
    print(con_read)
    f.close()

    f = open(filename)
    print("\n con for")
    for riga in f:
        print(riga)
    f.close()

    print("\n con with")
    with open(filename) as f:
        for riga in f:
            print(riga)

prova_lettura("lettureVarie.py")
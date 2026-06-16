import sqlite3

con = sqlite3.connect("dados.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS registros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    data TEXT NOT NULL,
    municipio TEXT NOT NULL,
    praia TEXT NOT NULL,
    ponto_referencia TEXT,

    tipo_plastico TEXT NOT NULL,
    morfologia TEXT NOT NULL,
    cor TEXT,

    matriz TEXT NOT NULL,
    zona TEXT NOT NULL,
    tipo_ensaio TEXT,

    quantidade INTEGER DEFAULT 1,

    fotos TEXT,

    observacoes TEXT
);
""")

con.commit()
con.close()

print("✅ Banco de dados criado com sucesso!")
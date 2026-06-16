CREATE TABLE registros (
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
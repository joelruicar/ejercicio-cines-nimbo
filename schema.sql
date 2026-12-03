-- La base de datos del informe (SQLite).

-- Los 10 cines de la cadena. Se cargan de data/cinemas.csv.
CREATE TABLE cinemas (
    id              INTEGER PRIMARY KEY,
    name            TEXT NOT NULL,
    box_office_code TEXT NOT NULL UNIQUE,   -- código del cine en la web de Butaquia
    normal_price    REAL NOT NULL           -- precio normal de la entrada, en euros
);

-- Una fila por cine y día, tal como la descarga el robot.
CREATE TABLE sales (
    cinema_id INTEGER NOT NULL REFERENCES cinemas (id),
    day       TEXT    NOT NULL,             -- 'AAAA-MM-DD'
    tickets   INTEGER NOT NULL,             -- entradas no canceladas
    total_eur REAL    NOT NULL,             -- ingresos netos del día, en euros
    refunded_tickets INTEGER NOT NULL DEFAULT 0, -- entradas reembolsadas
    refunded_eur REAL NOT NULL DEFAULT 0,        -- importe reembolsado, en euros
    PRIMARY KEY (cinema_id, day)
);

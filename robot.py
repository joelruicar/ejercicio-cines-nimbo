"""El robot de taquilla.

Cada noche entra en la web de Butaquia, descarga las ventas del día anterior de cada cine
y las guarda en la tabla `sales`.
"""
from html.parser import HTMLParser
import urllib.request

# Sin proxy: la web de Butaquia se simula en tu propio ordenador.
_opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class PageError(Exception):
    """La página de un cine no tiene lo que esperamos."""


def fetch_page(base_url, box_office_code, day):
    url = f"{base_url}/cine/{box_office_code}/ventas?fecha={day}"
    with _opener.open(url, timeout=10) as response:
        return response.read().decode("utf-8")


def parse_int(text):
    # "1.234" -> 1234
    return int(text.replace(".", ""))


def parse_euros(text):
    # "1.234,50 €" -> 1234.5
    # Arreglo del 16 de noviembre: quitar los puntos de miles antes de leer los decimales.
    return float(text.replace("€", "").replace(".", "").replace(",", ".").strip())


class _SessionsTableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found_table = False
        self.in_sessions_table = False
        self.row = None
        self.cell = None
        self.rows = []

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            classes = (dict(attrs).get("class") or "").split()
            if "sesiones" in classes:
                self.found_table = True
                self.in_sessions_table = True
            return
        if not self.in_sessions_table:
            return
        if tag == "tr":
            self.row = []
        elif tag == "td" and self.row is not None:
            self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag == "table" and self.in_sessions_table:
            self.in_sessions_table = False
            return
        if not self.in_sessions_table:
            return
        if tag == "td" and self.cell is not None and self.row is not None:
            self.row.append("".join(self.cell).strip())
            self.cell = None
        elif tag == "tr" and self.row is not None:
            if self.row:
                self.rows.append(self.row)
            self.row = None


def is_cancelled(status):
    return "cancelada" in status.casefold()


def read_session_totals(page, cinema_name, day):
    parser = _SessionsTableParser()
    parser.feed(page)
    if not parser.found_table or not parser.rows:
        raise PageError(f"No encuentro sesiones en la página de {cinema_name} del {day}.")

    tickets = 0
    total_eur = 0.0
    refunded_tickets = 0
    refunded_eur = 0.0
    for row in parser.rows:
        if len(row) != 5:
            raise PageError(f"Formato de sesión inesperado en la página de {cinema_name} del {day}.")
        try:
            session_tickets = parse_int(row[2])
            session_total = parse_euros(row[3])
        except ValueError as error:
            raise PageError(
                f"No puedo leer las ventas de una sesión de {cinema_name} del {day}."
            ) from error

        status = row[4].casefold()
        if is_cancelled(status):
            if "reembolsada" not in status:
                raise PageError(f"Sesión cancelada sin reembolso indicado en {cinema_name} del {day}.")
            refunded_tickets += session_tickets
            refunded_eur += session_total
        elif status == "realizada":
            tickets += session_tickets
            total_eur += session_total
        else:
            raise PageError(f"Estado de sesión desconocido en {cinema_name} del {day}: {row[4]}.")

    return tickets, total_eur, refunded_tickets, refunded_eur


def download_day(conn, base_url, day):
    """Descarga las ventas de un día (AAAA-MM-DD) de todos los cines y las guarda."""
    cinemas = conn.execute("SELECT id, name, box_office_code FROM cinemas ORDER BY id").fetchall()
    for cinema_id, name, code in cinemas:
        page = fetch_page(base_url, code, day)
        tickets, total_eur, refunded_tickets, refunded_eur = read_session_totals(page, name, day)

        conn.execute(
            """
            INSERT OR REPLACE INTO sales
                (cinema_id, day, tickets, total_eur, refunded_tickets, refunded_eur)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (cinema_id, day, tickets, total_eur, refunded_tickets, refunded_eur),
        )
    conn.commit()
    return len(cinemas)

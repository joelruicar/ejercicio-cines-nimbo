"""El robot de taquilla.

Cada noche entra en la web de Butaquia, descarga las ventas del día anterior de cada cine
y las guarda en la tabla `sales`.
"""
import re
import urllib.request

# Sin proxy: la web de Butaquia se simula en tu propio ordenador.
_opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class PageError(Exception):
    """La página de un cine no tiene lo que esperamos."""


def fetch_page(base_url, box_office_code, day):
    url = f"{base_url}/cine/{box_office_code}/ventas?fecha={day}"
    with _opener.open(url, timeout=10) as response:
        return response.read().decode("utf-8")


def read_field(page, field_id):
    """Texto del elemento con ese id, por ejemplo <td id="entradas">1.234</td> -> "1.234"."""
    match = re.search(r'id="' + re.escape(field_id) + r'"[^>]*>([^<]*)<', page)
    return match.group(1).strip() if match else None


def parse_int(text):
    # "1.234" -> 1234
    return int(text.replace(".", ""))


def parse_euros(text):
    # "1.234,50 €" -> 1234.5
    # Arreglo del 16 de noviembre: quitar los puntos de miles antes de leer los decimales.
    return float(text.replace("€", "").replace(".", "").replace(",", ".").strip())


def download_day(conn, base_url, day):
    """Descarga las ventas de un día (AAAA-MM-DD) de todos los cines y las guarda."""
    cinemas = conn.execute("SELECT id, name, box_office_code FROM cinemas ORDER BY id").fetchall()
    for cinema_id, name, code in cinemas:
        page = fetch_page(base_url, code, day)

        tickets = read_field(page, "entradas")
        if tickets is None:
            raise PageError(f'No encuentro las entradas (id="entradas") en la página de {name} del {day}.')
        total = read_field(page, "total-ventas") or read_field(page, "recaudacion")
        if total is None:
            raise PageError(f'No encuentro el total de ventas (id="total-ventas") en la página de {name} del {day}.')

        conn.execute(
            "INSERT OR REPLACE INTO sales (cinema_id, day, tickets, total_eur) VALUES (?, ?, ?, ?)",
            (cinema_id, day, parse_int(tickets), parse_euros(total)),
        )
    conn.commit()
    return len(cinemas)

"""El informe semanal que mandamos a Cines Nimbo cada lunes a las 10:00."""
from datetime import timedelta

DISCOUNT_PRICE = 4.90  # Martes Nimbo: todas las entradas a 4,90 €

DAY_NAMES = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
          "septiembre", "octubre", "noviembre", "diciembre"]


def fmt_int(n):
    # 12345 -> "12.345"
    return f"{n:,}".replace(",", ".")


def fmt_eur(amount):
    # 12345.5 -> "12.345,50 €"
    s = f"{amount:,.2f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".") + " €"


def week_title(start, end):
    if start.month == end.month:
        return f"Semana del lunes {start.day} al domingo {end.day} de {MONTHS[end.month - 1]} de {end.year}"
    return (f"Semana del lunes {start.day} de {MONTHS[start.month - 1]} "
            f"al domingo {end.day} de {MONTHS[end.month - 1]} de {end.year}")


def build_report(conn, week_start):
    """Devuelve el texto del informe de la semana que empieza el lunes `week_start`."""
    week_end = week_start + timedelta(days=6)
    tuesday = week_start + timedelta(days=1)

    week = conn.execute(
        """
        SELECT c.name, COALESCE(SUM(s.tickets), 0), COALESCE(SUM(s.total_eur), 0),
               COALESCE(SUM(s.refunded_eur), 0)
        FROM cinemas c
        LEFT JOIN sales s ON s.cinema_id = c.id AND s.day BETWEEN ? AND ?
        GROUP BY c.id
        ORDER BY c.id
        """,
        (week_start.isoformat(), week_end.isoformat()),
    ).fetchall()

    discount = conn.execute(
        """
        SELECT c.name, c.normal_price, COALESCE(s.tickets, 0), COALESCE(s.total_eur, 0),
               COALESCE(s.refunded_eur, 0)
        FROM cinemas c
        LEFT JOIN sales s ON s.cinema_id = c.id AND s.day = ?
        ORDER BY c.id
        """,
        (tuesday.isoformat(),),
    ).fetchall()

    lines = [
        "INFORME SEMANAL DE TAQUILLA · CINES NIMBO",
        week_title(week_start, week_end),
        "",
        f"{'Cine':<20}{'Entradas':>10}{'Ingresos netos':>18}{'Devoluciones':>18}",
        "-" * 66,
    ]
    for name, tickets, total, refunded in week:
        lines.append(f"{name:<20}{fmt_int(tickets):>10}{fmt_eur(total):>18}{fmt_eur(refunded):>18}")
    lines += [
        "-" * 66,
        f"{'TOTAL':<20}{fmt_int(sum(r[1] for r in week)):>10}"
        f"{fmt_eur(sum(r[2] for r in week)):>18}{fmt_eur(sum(r[3] for r in week)):>18}",
        "",
        "",
        f"MARTES NIMBO · martes {tuesday.day} de {MONTHS[tuesday.month - 1]}, "
        f"todas las entradas a {fmt_eur(DISCOUNT_PRICE)}",
        "",
        f"{'Cine':<20}{'Entradas':>10}{'Ingresos netos':>16}{'Devoluciones':>16}{'Coste descuento':>22}",
        "-" * 84,
    ]
    total_cost = 0
    for name, normal_price, tickets, total, refunded in discount:
        cost = tickets * (normal_price - DISCOUNT_PRICE)
        total_cost += cost
        lines.append(
            f"{name:<20}{fmt_int(tickets):>10}{fmt_eur(total):>16}"
            f"{fmt_eur(refunded):>16}{fmt_eur(cost):>22}"
        )
    lines += [
        "-" * 84,
        f"{'TOTAL':<20}{fmt_int(sum(r[2] for r in discount)):>10}"
        f"{fmt_eur(sum(r[3] for r in discount)):>16}"
        f"{fmt_eur(sum(r[4] for r in discount)):>16}{fmt_eur(total_cost):>22}",
        "",
        f"Coste del descuento = entradas del martes x (precio normal - {fmt_eur(DISCOUNT_PRICE)})",
        "Ingresos netos = ventas de sesiones realizadas; devoluciones = importe de sesiones canceladas.",
    ]
    return "\n".join(lines) + "\n"

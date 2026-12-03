from dash import html
import pandas as pd


def _kpi_card(title: str, value: str, meta: str) -> html.Div:
    return html.Div(
        className="kpi-card",
        children=[
            html.Div(title, className="kpi-title"),
            html.Div(value, className="kpi-value"),
            html.Div(meta, className="kpi-meta"),
        ],
    )


def _format_percent(value: float) -> str:
    return f"{value:.1f}".replace(".", ",") + "%"


def build_kpi_cards(df: pd.DataFrame) -> html.Div:
    total = len(df)
    if total == 0:
        return html.Div(
            className="kpi-grid",
            children=[
                _kpi_card("Participantes no recorte", "0", "Sem registros para os filtros atuais"),
                _kpi_card("Participantes ativas", "0", "Retenção: 0,0% de 0 status válidos"),
                _kpi_card("Participantes inativas", "0", "Inatividade: 0,0% de 0 status válidos"),
                _kpi_card("Alto risco de evasão", "0", "0,0% de 0 classificações válidas"),
            ],
        )

    ativas = int((df["status"] == "ATIVA").sum())
    inativas = int((df["status"] == "INATIVA").sum())
    valid_status = ativas + inativas
    taxa_inatividade = (inativas / valid_status * 100.0) if valid_status > 0 else 0.0
    taxa_retencao = (ativas / valid_status * 100.0) if valid_status > 0 else 0.0

    alto_risco = int((df["risco_evasao"] == "Alto Risco").sum())
    valid_risk = int(df["risco_evasao"].notna().sum())
    pct_alto_risco = (alto_risco / valid_risk * 100.0) if valid_risk > 0 else 0.0

    idade_media = df["idade"].mean()
    idade_valid = int(df["idade"].notna().sum())
    idade_txt = (
        f"Idade média: {idade_media:.1f} anos; n: {idade_valid}"
        if pd.notna(idade_media)
        else "Idade média: N/D; n: 0"
    )

    return html.Div(
        className="kpi-grid",
        children=[
            _kpi_card("Participantes no recorte", f"{total}", idade_txt),
            _kpi_card(
                "Participantes ativas",
                f"{ativas}",
                f"Retenção: {_format_percent(taxa_retencao)} de {valid_status} status válidos",
            ),
            _kpi_card(
                "Participantes inativas",
                f"{inativas}",
                f"Inatividade: {_format_percent(taxa_inatividade)} de {valid_status} status válidos",
            ),
            _kpi_card(
                "Alto risco de evasão",
                f"{alto_risco}",
                f"{_format_percent(pct_alto_risco)} de {valid_risk} classificações válidas",
            ),
        ],
    )
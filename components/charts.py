import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

LIKERT_COLORS = {
    "1 - Nunca": "#25855a",
    "2 - Raramente": "#83b9a1",
    "3 - Às vezes": "#e6bb50",
    "4 - Frequentemente": "#e8843a",
    "5 - Quase sempre": "#c04452",
}

PAPEL_COLORS = {
    "Embaixadora": "#0072b2",
    "Mentora": "#e69f00",
    "Mentorada": "#009e73",
    "nao iniciou no projeto": "#7a8696",
    "Não informado": "#c8d0d9",
}

STATUS_COLORS = {
    "ATIVA": "#25855a",
    "INATIVA": "#c04452",
    "NÃO INFORMADO": "#8b96a5",
}

ETNIA_COLORS = {
    "Branca": "#0072b2",
    "Parda": "#e69f00",
    "Preta": "#009e73",
    "Amarela": "#cc79a7",
    "Não informada": "#8b96a5",
}

TRABALHO_COLORS = {
    "Apenas estudando": "#0072b2",
    "Estágio remunerado": "#e69f00",
    "Trabalho TI (CLT/PJ)": "#009e73",
    "Trabalho fora de TI": "#d55e00",
    "Sem ocupação / Em busca": "#cc79a7",
    "Empreendedora / Freelancer": "#56b4e9",
    "Estudando + Projeto/Extensão": "#6a4c93",
    "Outros": "#555555",
    "Não informado": "#b8c0cc",
}

TRABALHO_ORDER = [
    "Apenas estudando",
    "Estágio remunerado",
    "Trabalho TI (CLT/PJ)",
    "Trabalho fora de TI",
    "Sem ocupação / Em busca",
    "Empreendedora / Freelancer",
    "Estudando + Projeto/Extensão",
    "Outros",
    "Não informado",
]

GROUPING_LABELS = {
    "turno": "Turno",
    "curso": "Curso",
    "instituicao": "Instituição (IES)",
    "papel": "Papel no projeto",
    "tipo_instituicao": "Tipo de instituição",
}


def _style_figure(fig: go.Figure) -> go.Figure:
    fig.update_layout(
        colorway=[
            "#0072b2",
            "#e69f00",
            "#009e73",
            "#d55e00",
            "#cc79a7",
            "#56b4e9",
            "#6a4c93",
            "#555555",
        ],
        font={"family": "Inter, Segoe UI, sans-serif", "size": 11, "color": "#43546b"},
        title_font={"family": "Inter, Segoe UI, sans-serif", "size": 15, "color": "#172b4d"},
        title_x=0.02,
        title_xanchor="left",
        margin={"l": 18, "r": 16, "t": 58},
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        hoverlabel={
            "bgcolor": "#ffffff",
            "bordercolor": "#d9e2ec",
            "font": {"family": "Inter, Segoe UI, sans-serif", "size": 11, "color": "#172b4d"},
        },
        legend={
            "font": {"size": 11},
            "title_font": {"size": 11},
            "bgcolor": "rgba(255,255,255,0.8)",
            "borderwidth": 0,
        },
    )
    fig.update_xaxes(
        showgrid=True,
        gridcolor="#e8edf3",
        zeroline=False,
        automargin=True,
        tickfont={"size": 11, "color": "#52657d"},
        title_font={"size": 11, "color": "#43546b"},
    )
    fig.update_yaxes(
        showgrid=False,
        automargin=True,
        tickfont={"size": 11, "color": "#52657d"},
        title_font={"size": 11, "color": "#43546b"},
    )
    return fig


def _empty_fig(title: str) -> go.Figure:
    fig = go.Figure()
    fig.update_layout(
        title=title,
        annotations=[
            {
                "text": "Sem dados disponíveis para os filtros selecionados.",
                "xref": "paper",
                "yref": "paper",
                "x": 0.5,
                "y": 0.5,
                "showarrow": False,
                "font": {"size": 13, "color": "#64748b"},
            }
        ],
        template="plotly_white",
        height=300,
    )
    return _style_figure(fig)


def chart_pertencimento_vs_desistir(df: pd.DataFrame) -> go.Figure:
    sub = df.dropna(subset=["sentimento_pertencimento", "pensou_em_desistir"]).copy()
    if sub.empty:
        return _empty_fig("Pertencimento vs. Frequência de Pensamento em Desistir")

    sub["pert_num"] = sub["sentimento_pertencimento"].astype(int)
    sub["des_num"] = sub["pensou_em_desistir"].astype(int)
    sub["pert_label"] = sub["pert_num"].map(
        {
            1: "1 - Muito Baixo",
            2: "2 - Baixo",
            3: "3 - Médio",
            4: "4 - Alto",
            5: "5 - Muito Alto",
        }
    )
    sub["des_label"] = sub["des_num"].map(
        {
            1: "1 - Nunca",
            2: "2 - Raramente",
            3: "3 - Às vezes",
            4: "4 - Frequentemente",
            5: "5 - Quase sempre",
        }
    )

    agg = (
        sub.groupby(["pert_num", "pert_label", "des_num", "des_label"], as_index=False)
        .size()
        .rename(columns={"size": "qtd"})
    )
    agg["total_pertencimento"] = agg.groupby("pert_num")["qtd"].transform("sum")
    agg["pct"] = agg["qtd"] / agg["total_pertencimento"] * 100.0
    agg = agg.sort_values(["pert_num", "des_num"])

    fig = px.bar(
        agg,
        x="pct",
        y="pert_label",
        color="des_label",
        orientation="h",
        category_orders={
            "pert_label": [
                "1 - Muito Baixo",
                "2 - Baixo",
                "3 - Médio",
                "4 - Alto",
                "5 - Muito Alto",
            ],
            "des_label": [
                "1 - Nunca",
                "2 - Raramente",
                "3 - Às vezes",
                "4 - Frequentemente",
                "5 - Quase sempre",
            ],
        },
        color_discrete_map=LIKERT_COLORS,
        custom_data=["qtd", "pct", "total_pertencimento"],
        title="Sentimento de Pertencimento vs. Pensamento em Desistir (100%)",
    )
    fig.update_traces(
        hovertemplate=(
            "<b>Pertencimento: %{y}</b><br>"
            "Pensamento em desistir: %{fullData.name}<br>"
            "Proporção: %{customdata[1]:.1f}%<br>"
            "Respostas: %{customdata[0]:.0f} de %{customdata[2]:.0f}"
            "<extra></extra>"
        )
    )
    fig.update_layout(
        barmode="stack",
        xaxis_title="Respostas válidas em cada nível de pertencimento (%)",
        yaxis_title="Sentimento de Pertencimento",
        legend_title="Pensou em Desistir",
        xaxis={"range": [0, 100], "tickvals": [0, 20, 40, 60, 80, 100], "ticksuffix": "%"},
        template="plotly_white",
        height=320,
    )
    return _style_figure(fig)


def chart_papeis_por_ies(df: pd.DataFrame) -> go.Figure:
    if df.empty:
        return _empty_fig("Distribuição dos Papéis por IES")

    agg = df.groupby(["instituicao", "papel"], as_index=False).size().rename(columns={"size": "qtd"})
    ordem_ies = (
        agg.groupby("instituicao")["qtd"]
        .sum()
        .sort_values(ascending=True)
        .index.tolist()
    )

    fig = px.bar(
        agg,
        x="qtd",
        y="instituicao",
        color="papel",
        barmode="group",
        orientation="h",
        category_orders={"instituicao": ordem_ies},
        color_discrete_map=PAPEL_COLORS,
        title="Número de participantes por papel e IES",
    )
    fig.update_traces(
        hovertemplate=(
            "<b>Instituição: %{y}</b><br>"
            "Papel no projeto: %{fullData.name}<br>"
            "Participantes: %{x:.0f}"
            "<extra></extra>"
        )
    )
    fig.update_layout(
        xaxis_title="Número de Participantes",
        yaxis_title="Instituição de Ensino (IES)",
        legend_title="Papel no Projeto",
        template="plotly_white",
        height=320,
    )
    return _style_figure(fig)


def chart_cursos_por_papel_100(df: pd.DataFrame) -> go.Figure:
    if df.empty:
        return _empty_fig("Proporção de Papéis por Curso Acadêmico")

    agg = df.groupby(["curso", "papel"], as_index=False).size().rename(columns={"size": "qtd"})
    agg["total_curso"] = agg.groupby("curso")["qtd"].transform("sum")
    agg["pct"] = agg["qtd"] / agg["total_curso"] * 100.0
    ordem_cursos = agg.groupby("curso")["qtd"].sum().sort_values(ascending=True).index.tolist()

    fig = px.bar(
        agg,
        x="pct",
        y="curso",
        color="papel",
        barmode="stack",
        orientation="h",
        category_orders={"curso": ordem_cursos},
        color_discrete_map=PAPEL_COLORS,
        custom_data=["qtd", "pct", "total_curso"],
        title="Composição dos papéis por curso (100%)",
    )
    fig.update_traces(
        hovertemplate=(
            "<b>Curso: %{y}</b><br>"
            "Papel no projeto: %{fullData.name}<br>"
            "Proporção: %{customdata[1]:.1f}%<br>"
            "Participantes: %{customdata[0]:.0f} de %{customdata[2]:.0f}"
            "<extra></extra>"
        )
    )
    fig.update_layout(
        xaxis_title="Proporção de Participantes (pct)",
        yaxis_title="Curso Acadêmico",
        legend_title="Papel",
        template="plotly_white",
        height=320,
    )
    return _style_figure(fig)


def _dot_plot_inatividade(df: pd.DataFrame, group_col: str, title: str, y_label: str) -> go.Figure:
    valid = df[df["status"].isin(["ATIVA", "INATIVA"])]
    if valid.empty:
        return _empty_fig(title)

    agg = (
        valid.groupby(group_col, as_index=False)
        .agg(total=("status", "count"), inativas=("is_inativa", "sum"))
    )
    agg["taxa_inatividade"] = agg["inativas"] / agg["total"] * 100.0
    agg = agg.sort_values("taxa_inatividade", ascending=True)

    fig = go.Figure()
    for _, row in agg.iterrows():
        fig.add_shape(
            type="line",
            x0=0,
            x1=row["taxa_inatividade"],
            y0=row[group_col],
            y1=row[group_col],
            line={"color": "#b7c5d5", "width": 2},
        )

    fig.add_trace(
        go.Scatter(
            x=agg["taxa_inatividade"],
            y=agg[group_col],
            mode="markers+text",
            text=[f"{rate:.1f}%".replace(".", ",") for rate in agg["taxa_inatividade"]],
            textposition=[
                "middle left" if rate >= 85 else "middle right"
                for rate in agg["taxa_inatividade"]
            ],
            textfont={"size": 10, "color": "#172b4d"},
            marker={
                "size": 10,
                "color": "#c04452",
                "line": {"color": "#ffffff", "width": 1.5},
            },
            customdata=agg[["inativas", "total"]],
            hovertemplate=(
                "<b>Grupo: %{y}</b><br>"
                "Taxa de inatividade: %{x:.1f}%<br>"
                "Participantes inativas: %{customdata[0]:.0f}<br>"
                "Total válido: %{customdata[1]:.0f}"
                "<extra></extra>"
            ),
        )
    )
    fig.update_layout(
        title=title,
        xaxis_title="Taxa de inatividade (%)",
        yaxis_title=y_label,
        xaxis={
            "range": [0, 100],
            "tickmode": "array",
            "tickvals": [0, 20, 40, 60, 80, 100],
            "ticktext": ["0%", "20%", "40%", "60%", "80%", "100%"],
        },
        yaxis={
            "categoryorder": "array",
            "categoryarray": agg[group_col].tolist(),
            "autorange": "reversed",
        },
        showlegend=False,
        template="plotly_white",
        height=320,
    )
    return _style_figure(fig)


def chart_inatividade_por_turno(df: pd.DataFrame) -> go.Figure:
    return chart_inatividade_por_atributo(df, "turno")


def chart_inatividade_por_curso(df: pd.DataFrame) -> go.Figure:
    return chart_inatividade_por_atributo(df, "curso")


def chart_inatividade_por_atributo(df: pd.DataFrame, group_col: str) -> go.Figure:
    if group_col not in GROUPING_LABELS:
        raise ValueError(f"Atributo inválido para agrupar a taxa de inatividade: {group_col}")

    label = GROUPING_LABELS[group_col]
    return _dot_plot_inatividade(
        df,
        group_col=group_col,
        title=f"Taxa de inatividade por {label}",
        y_label=label,
    )


def chart_status_por_curso_100(df: pd.DataFrame) -> go.Figure:
    return chart_status_por_atributo(df, "curso")


def chart_status_por_atributo(df: pd.DataFrame, group_col: str) -> go.Figure:
    if group_col not in GROUPING_LABELS:
        raise ValueError(f"Atributo inválido para agrupar o status: {group_col}")

    group_label = GROUPING_LABELS[group_col]
    valid = df[df["status"].isin(["ATIVA", "INATIVA"])]
    if valid.empty:
        return _empty_fig(f"Proporção de participantes ativas e inativas por {group_label}")

    agg = valid.groupby([group_col, "status"], as_index=False).size().rename(columns={"size": "qtd"})
    agg["total_grupo"] = agg.groupby(group_col)["qtd"].transform("sum")
    agg["pct"] = agg["qtd"] / agg["total_grupo"] * 100.0

    inativas_pct = (
        agg[agg["status"] == "INATIVA"]
        .set_index(group_col)["pct"]
        .reindex(agg[group_col].unique(), fill_value=0.0)
        .sort_values(ascending=True)
    )
    ordem_grupos = inativas_pct.index.tolist()

    fig = px.bar(
        agg,
        x="pct",
        y=group_col,
        color="status",
        barmode="stack",
        orientation="h",
        category_orders={group_col: ordem_grupos, "status": ["ATIVA", "INATIVA"]},
        color_discrete_map=STATUS_COLORS,
        custom_data=["qtd", "pct", "total_grupo"],
        title=f"Proporção de participantes ativas e inativas por {group_label} (100%)",
    )
    fig.update_traces(
        hovertemplate=(
            "<b>Grupo: %{y}</b><br>"
            "Status: %{fullData.name}<br>"
            "Proporção: %{customdata[1]:.1f}%<br>"
            "Participantes: %{customdata[0]:.0f} de %{customdata[2]:.0f}"
            "<extra></extra>"
        )
    )
    fig.update_layout(
        xaxis_title="Participantes com status válido (%)",
        yaxis_title=group_label,
        legend_title="Status",
        xaxis={"range": [0, 100], "tickvals": [0, 20, 40, 60, 80, 100], "ticksuffix": "%"},
        template="plotly_white",
        height=320,
    )
    return _style_figure(fig)


def chart_trabalho_por_renda(df: pd.DataFrame) -> go.Figure:
    if df.empty:
        return _empty_fig("Situação de Trabalho por Faixa de Renda Familiar")

    agg = (
        df.groupby(["renda_familiar", "situacao_prof_padronizada"], as_index=False)
        .size()
        .rename(columns={"size": "qtd"})
    )
    renda_order = [
        faixa
        for faixa in [
            "Até 1 salário mínimo.",
            "Entre 1 e 3 salários mínimos.",
            "Entre 3 e 6 salários mínimos.",
            "Acima de 6 salários mínimos.",
            "Não informada",
        ]
        if faixa in agg["renda_familiar"].unique()
    ]
    renda_order.extend(
        sorted(set(agg["renda_familiar"]) - set(renda_order))
    )
    trabalho_order = [
        categoria for categoria in TRABALHO_ORDER
        if categoria in agg["situacao_prof_padronizada"].unique()
    ]
    trabalho_order.extend(
        sorted(set(agg["situacao_prof_padronizada"]) - set(trabalho_order))
    )

    fig = px.bar(
        agg,
        x="renda_familiar",
        y="qtd",
        color="situacao_prof_padronizada",
        barmode="group",
        category_orders={
            "renda_familiar": renda_order,
            "situacao_prof_padronizada": trabalho_order,
        },
        color_discrete_map=TRABALHO_COLORS,
        custom_data=["qtd"],
        title="Situação de trabalho por faixa de renda familiar",
    )
    fig.update_traces(
        hovertemplate=(
            "<b>Faixa de renda: %{x}</b><br>"
            "Situação profissional: %{fullData.name}<br>"
            "Participantes: %{customdata[0]:.0f}"
            "<extra></extra>"
        )
    )
    fig.update_layout(
        xaxis_title="Faixa de Renda Familiar",
        yaxis_title="Número de participantes",
        legend_title="Situação Profissional",
        template="plotly_white",
        height=320,
    )
    return _style_figure(fig)


def chart_etnia_por_ies(df: pd.DataFrame) -> go.Figure:
    if df.empty:
        return _empty_fig("Composição Étnico-Racial por IES")

    agg = df.groupby(["instituicao", "etnia"], as_index=False).size().rename(columns={"size": "qtd"})
    ordem_ies = (
        agg.groupby("instituicao")["qtd"]
        .sum()
        .sort_values(ascending=True)
        .index.tolist()
    )

    fig = px.bar(
        agg,
        x="qtd",
        y="instituicao",
        color="etnia",
        barmode="stack",
        orientation="h",
        category_orders={
            "instituicao": ordem_ies,
            "etnia": ["Branca", "Parda", "Preta", "Amarela", "Não informada"],
        },
        color_discrete_map=ETNIA_COLORS,
        custom_data=["qtd"],
        title="Composição Étnico-Racial das Participantes por IES",
    )
    fig.update_traces(
        hovertemplate=(
            "<b>Instituição: %{y}</b><br>"
            "Raça/cor: %{fullData.name}<br>"
            "Participantes: %{customdata[0]:.0f}"
            "<extra></extra>"
        )
    )
    fig.update_layout(
        xaxis_title="Número de participantes",
        yaxis_title="Instituição de Ensino",
        legend_title="Etnia",
        template="plotly_white",
        height=320,
    )
    return _style_figure(fig)


def chart_desistir_por_experiencia_100(df: pd.DataFrame) -> go.Figure:
    sub = df.dropna(subset=["pensou_em_desistir"]).copy()
    if sub.empty:
        return _empty_fig("Pensamento em Desistir Conforme Experiência Prévia")

    sub["des_num"] = sub["pensou_em_desistir"].astype(int)
    sub["des_label"] = sub["des_num"].map(
        {
            1: "1 - Nunca",
            2: "2 - Raramente",
            3: "3 - Às vezes",
            4: "4 - Frequentemente",
            5: "5 - Quase sempre",
        }
    )

    agg = sub.groupby(["experiencia", "des_num", "des_label"], as_index=False).size().rename(columns={"size": "qtd"})
    agg["total_experiencia"] = agg.groupby("experiencia")["qtd"].transform("sum")
    agg["pct"] = agg["qtd"] / agg["total_experiencia"] * 100.0
    agg = agg.sort_values("des_num")

    ordem_exp = [e for e in ["Mais de 3 anos.", "Entre 1 e 3 anos.", "Menos de 1 ano.", "Nenhuma experiência."] if e in agg["experiencia"].unique()]
    restantes = [e for e in agg["experiencia"].unique() if e not in ordem_exp]
    ordem_exp = ordem_exp + restantes

    fig = px.bar(
        agg,
        x="pct",
        y="experiencia",
        color="des_label",
        barmode="stack",
        orientation="h",
        category_orders={
            "experiencia": ordem_exp,
            "des_label": [
                "1 - Nunca",
                "2 - Raramente",
                "3 - Às vezes",
                "4 - Frequentemente",
                "5 - Quase sempre",
            ],
        },
        color_discrete_map=LIKERT_COLORS,
        custom_data=["qtd", "pct", "total_experiencia"],
        title="Frequência de Pensamento em Desistir por Experiência Prévia (100%)",
    )
    fig.update_traces(
        hovertemplate=(
            "<b>Experiência prévia: %{y}</b><br>"
            "Frequência de desistência: %{fullData.name}<br>"
            "Proporção: %{customdata[1]:.1f}%<br>"
            "Respostas: %{customdata[0]:.0f} de %{customdata[2]:.0f}"
            "<extra></extra>"
        )
    )
    fig.update_layout(
        xaxis_title="Respostas válidas em cada experiência (%)",
        yaxis_title="Experiência Prévia em Programação",
        legend_title="Pensou em Desistir",
        xaxis={"range": [0, 100], "tickvals": [0, 20, 40, 60, 80, 100], "ticksuffix": "%"},
        template="plotly_white",
        height=320,
    )
    return _style_figure(fig)
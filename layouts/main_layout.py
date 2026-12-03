from dash import dcc, html
from components import build_filters_panel, build_kpi_cards
from data import get_filter_options
import pandas as pd


def build_main_layout(df: pd.DataFrame) -> html.Div:
    options = get_filter_options(df)

    return html.Div(
        className="app-container",
        children=[
            html.Header(
                className="app-header",
                children=[
                    html.Div(
                        className="app-heading",
                        children=[
                            html.Div("SWITAB • PAINEL ANALÍTICO", className="app-kicker"),
                            html.H1(
                                "Permanência acadêmica",
                                className="app-title",
                            ),
                            html.P(
                                "Análise de participação, trajetória acadêmica e contexto socioeconômico.",
                                className="app-subtitle",
                            ),
                        ]
                    ),
                ],
            ),
            build_filters_panel(options),
            html.Details(
                className="about-panel",
                children=[
                    html.Summary("Sobre o projeto"),
                    html.Div(
                        className="about-content",
                        children=html.P(
                            (
                                "O painel SWITAB apresenta dados da iniciativa WITAB, sigla de "
                                "Supporting Women in Technology Across Borders (Apoiando Mulheres na "
                                "Tecnologia Através das Fronteiras). Em Pernambuco, a iniciativa busca "
                                "enfrentar a sub-representação e a evasão de mulheres em cursos de "
                                "tecnologia e computação, fortalecendo redes de mentoria e apoio. "
                                "A base, descrita na documentação do projeto como anonimizada, foi "
                                "consolidada ao longo do ciclo de 2026 e reúne "
                                f"{len(df)} registros, com {df['id'].nunique()} identificadores distintos. "
                                "A unidade de observação é o registro da base, que reúne informações "
                                "acadêmicas, sociodemográficas e socioeconômicas, além de respostas "
                                "ordinais de 1 a 5 sobre pertencimento e pensamento em desistir. "
                                "Os indicadores são descritivos e atualizados pelos filtros. Campos "
                                "categóricos sem resposta são identificados como não informados, quando "
                                "aplicável; cada gráfico percentual mostra a contagem e o denominador "
                                "válido ao passar o cursor. Nos indicadores de status, são considerados "
                                "apenas registros com status ATIVA ou INATIVA. A classificação de risco "
                                "usa o campo risco_evasao fornecido na base; se esse campo estiver ausente "
                                "ou inteiramente vazio, a aplicação calcula uma categoria exploratória: "
                                "alto quando pensamento em desistir é 4 ou 5 e pertencimento é 1 ou 2; "
                                "médio quando essa condição de alto não se aplica e pensamento em desistir "
                                "é 3 ou mais ou pertencimento é 1 ou 2; baixo nos demais casos. Antes "
                                "de compartilhar a base ou publicar resultados, confirme com a coordenação "
                                "as condições de consentimento, autorização de uso e aprovação ou "
                                "dispensa ética aplicáveis. Este painel não atesta que essas etapas "
                                "foram cumpridas."
                            ),
                            className="about-copy",
                        ),
                    ),
                ],
            ),
            html.Section(
                className="summary-section",
                children=[
                    html.Div(
                        className="section-heading",
                        children=[
                            html.H2("Indicadores", className="section-title"),
                            html.P(
                                "Resumo atualizado conforme os filtros selecionados.",
                                className="section-description",
                            ),
                        ],
                    ),
                    html.Div(id="kpi-container", children=build_kpi_cards(df)),
                ],
            ),
            dcc.Tabs(
                id="chart-tabs",
                value="permanencia",
                className="charts-tabs",
                parent_className="tabs-shell",
                content_className="charts-tab-content",
                children=[
                    dcc.Tab(
                        label="Permanência",
                        value="permanencia",
                        className="dashboard-tab",
                        selected_className="dashboard-tab-selected",
                        children=[
                            html.P(
                                "Pergunta analítica: como a distribuição do pensamento em desistir varia conforme o pertencimento e a experiência prévia? A leitura é descritiva, sem inferência causal.",
                                className="tab-description",
                            ),
                            html.Div(
                                className="charts-grid",
                                children=[
                                    html.Div(className="chart-card", children=[dcc.Graph(id="fig-pertencimento-desistir")]),
                                    html.Div(className="chart-card", children=[dcc.Graph(id="fig-desistir-experiencia-100")]),
                                ],
                            )
                        ],
                    ),
                    dcc.Tab(
                        label="Status das participantes",
                        value="evasao",
                        className="dashboard-tab",
                        selected_className="dashboard-tab-selected",
                        children=[
                            html.P(
                                "Compare a taxa de inatividade, calculada entre status válidos, com a proporção de participantes ativas e inativas no mesmo agrupamento.",
                                className="tab-description",
                            ),
                            html.Section(
                                className="status-panel",
                                children=[
                                    html.Div(
                                        className="chart-filter",
                                        children=[
                                            html.Label(
                                                "Agrupar os gráficos por",
                                                htmlFor="filter-inactivity-group",
                                                className="filter-label",
                                            ),
                                            dcc.Dropdown(
                                                id="filter-inactivity-group",
                                                options=[
                                                    {"label": "Turno", "value": "turno"},
                                                    {"label": "Curso", "value": "curso"},
                                                    {"label": "Instituição (IES)", "value": "instituicao"},
                                                    {"label": "Papel no projeto", "value": "papel"},
                                                    {"label": "Tipo de instituição", "value": "tipo_instituicao"},
                                                ],
                                                value="turno",
                                                clearable=False,
                                                searchable=False,
                                            ),
                                        ],
                                    ),
                                    html.Div(
                                        className="charts-grid",
                                        children=[
                                            html.Div(className="chart-card", children=[dcc.Graph(id="fig-inatividade-agrupada")]),
                                            html.Div(className="chart-card", children=[dcc.Graph(id="fig-status-agrupado")]),
                                        ],
                                    ),
                                ],
                            )
                        ],
                    ),
                    dcc.Tab(
                        label="Participação acadêmica",
                        value="participacao",
                        className="dashboard-tab",
                        selected_className="dashboard-tab-selected",
                        children=[
                            html.P(
                                "Compare o volume de participantes por papel e instituição com a composição proporcional dos papéis em cada curso.",
                                className="tab-description",
                            ),
                            html.Div(
                                className="charts-grid",
                                children=[
                                    html.Div(className="chart-card", children=[dcc.Graph(id="fig-papeis-ies")]),
                                    html.Div(className="chart-card", children=[dcc.Graph(id="fig-cursos-papel-100")]),
                                ],
                            )
                        ],
                    ),
                    dcc.Tab(
                        label="Perfil socioeconômico",
                        value="perfil",
                        className="dashboard-tab",
                        selected_className="dashboard-tab-selected",
                        children=[
                            html.P(
                                "Compare o número de participantes por situação profissional em cada faixa de renda e por raça/cor em cada instituição.",
                                className="tab-description",
                            ),
                            html.Div(
                                className="charts-grid",
                                children=[
                                    html.Div(className="chart-card", children=[dcc.Graph(id="fig-trabalho-renda")]),
                                    html.Div(className="chart-card", children=[dcc.Graph(id="fig-etnia-ies")]),
                                ],
                            )
                        ],
                    ),
                ],
            ),
        ],
    )
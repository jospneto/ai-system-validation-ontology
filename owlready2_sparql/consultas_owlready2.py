# -*- coding: utf-8 -*-
"""Roda as consultas SPARQL das CQs do ORSD com OwlReady2 (HermiT) sobre a cópia de raciocínio.
Requisitos: Python 3, Java instalado (no PATH) e `pip install owlready2`.
Uso: python consultas_owlready2.py   (com reasoning_copy.owl na mesma pasta)"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass

from owlready2 import default_world, get_ontology, sync_reasoner_hermit

# Se o Java não estiver no PATH, descomente e ajuste:
# import owlready2
# owlready2.JAVA_EXE = r"C:\Program Files\Java\jdk-11\bin\java.exe"

AQUI = os.path.dirname(os.path.abspath(__file__))
ONTOLOGIA_PATH = os.path.join(AQUI, "reasoning_copy.owl")
SAIDA_PATH = os.path.join(AQUI, "resultados_sparql.md")

PREFIXOS = """PREFIX : <http://www.semanticweb.org/netop/ontologies/2026/11/ai-ethics-validation-ontology#>
PREFIX gufo: <http://purl.org/nemo/gufo#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
"""


@dataclass(frozen=True)
class Consulta:
    cq: str
    descricao: str
    sparql: str


CONSULTAS = [
    Consulta(
        "CQ1/CQ2",
        "Quais são os critérios éticos (tipos) considerados e como se classificam?",
        """SELECT ?criterio ?rotulo WHERE {
            ?criterio rdfs:subClassOf :EthicalCriterion .
            ?criterio rdfs:label ?rotulo .
            FILTER(lang(?rotulo)='pt')
            FILTER(?criterio IN (:Transparency, :Fairness, :Privacy, :Accountability))
        } ORDER BY ?rotulo""",
    ),
    Consulta(
        "CQ3",
        "Qual instrumento normativo estabelece cada critério?",
        """SELECT ?criterio ?instrumento WHERE {
            ?c :establishes_1 ?i .
            ?c rdfs:label ?criterio .
            ?i rdfs:label ?instrumento .
            FILTER(lang(?criterio)='pt' && lang(?instrumento)='pt')
        } ORDER BY ?criterio""",
    ),
    Consulta(
        "CQ4",
        "O instrumento que estabelece o critério é legislação ou framework? (via classes definidas)",
        """SELECT ?criterio ?origem WHERE {
            ?c a ?o .
            ?c rdfs:label ?criterio .
            ?o rdfs:label ?origem .
            FILTER(?o IN (:LegislationBasedCriterion, :FrameworkBasedCriterion))
            FILTER(lang(?criterio)='pt' && lang(?origem)='pt')
        } ORDER BY ?criterio""",
    ),
    Consulta(
        "CQ6",
        "Em qual domínio cada software gerado por IA é aplicado?",
        """SELECT ?software ?dominio WHERE {
            ?d :appliedIn ?s .
            ?s rdfs:label ?software .
            ?d rdfs:label ?dominio .
            FILTER(lang(?software)='pt' && lang(?dominio)='pt')
        } ORDER BY ?software""",
    ),
    Consulta(
        "CQ7",
        "Quais critérios são aplicáveis a cada domínio?",
        """SELECT ?dominio ?criterio WHERE {
            ?d :applicableIn ?c .
            ?d rdfs:label ?dominio .
            ?c rdfs:label ?criterio .
            FILTER(lang(?dominio)='pt' && lang(?criterio)='pt')
        }""",
    ),
    Consulta(
        "CQ8/CQ9",
        "Quais softwares foram avaliados como não conformes (resultado 'Violado')? (classe definida NonConformingSoftware, inferida)",
        """SELECT ?software WHERE {
            ?s a :NonConformingSoftware .
            ?s rdfs:label ?software .
            FILTER(lang(?software)='pt')
        }""",
    ),
    Consulta(
        "CQ9",
        "Qual é o resultado da avaliação de conformidade de cada software?",
        """SELECT ?software ?resultado WHERE {
            ?a a :ComplianceAssessment .
            ?a gufo:mediates ?s .
            ?s gufo:wasCreatedIn ?z .
            ?a gufo:mediates ?r .
            ?r a ?cls .
            ?cls rdfs:subClassOf :ComplianceResult .
            ?s rdfs:label ?software .
            ?cls rdfs:label ?resultado .
            FILTER(lang(?software)='pt' && lang(?resultado)='pt')
            FILTER(?cls IN (:Fulfilled, :Violated))
        } ORDER BY ?software""",
    ),
    Consulta(
        "CQ10",
        "Quais agentes avaliaram cada software? (analista de qualidade e comitê de ética)",
        """SELECT ?software ?avaliador WHERE {
            ?a a :ComplianceAssessment .
            ?a gufo:mediates ?s .
            ?s gufo:wasCreatedIn ?z .
            ?a ?p ?av .
            FILTER(?p IN (:complianceAssessmentHasQualityAnalyst, :complianceAssessmentHasEthicsCommittee))
            ?s rdfs:label ?software .
            ?av rdfs:label ?avaliador .
            FILTER(lang(?software)='pt' && lang(?avaliador)='pt')
        } ORDER BY ?software ?avaliador""",
    ),
    Consulta(
        "CQ11",
        "Qual é o nível de risco de cada IA generativa?",
        """SELECT ?ia ?risco WHERE {
            ?r gufo:inheresIn ?g .
            ?g a :GenerativeAI .
            ?g rdfs:label ?ia .
            ?r a ?cls .
            ?cls rdfs:subClassOf :RiskLevel .
            ?cls rdfs:label ?risco .
            FILTER(lang(?ia)='pt' && lang(?risco)='pt')
        } ORDER BY ?ia""",
    ),
    Consulta(
        "CQ11b",
        "Quais IAs generativas são de risco alto ou crítico? (classe definida HighRiskGenerativeAI, inferida)",
        """SELECT ?ia WHERE {
            ?g a :HighRiskGenerativeAI .
            ?g rdfs:label ?ia .
            FILTER(lang(?ia)='pt')
        }""",
    ),
    Consulta(
        "CQ12",
        "Qual IA generativa gerou cada software?",
        """SELECT ?software ?ia WHERE {
            ?g a :GenerativeAI .
            ?g gufo:participatedIn ?e .
            ?s gufo:wasCreatedIn ?e .
            ?s rdfs:label ?software .
            ?g rdfs:label ?ia .
            FILTER(lang(?software)='pt' && lang(?ia)='pt')
        } ORDER BY ?software""",
    ),
]


def carregar_ontologia(caminho: str):
    uri = "file://" + caminho.replace("\\", "/")
    onto = get_ontology(uri).load()
    with onto:
        sync_reasoner_hermit(infer_property_values=False)
    return onto


def extrair_variaveis(sparql: str) -> list[str]:
    match = re.search(r"SELECT\s+(.*?)\s+WHERE", sparql, re.IGNORECASE | re.DOTALL)
    return re.findall(r"\?(\w+)", match.group(1)) if match else []


def formatar_celula(celula) -> str:
    return str(getattr(celula, "name", celula))


def formatar_tabela(variaveis: list[str], resultados: list) -> str:
    if not resultados:
        return "_Nenhum resultado._"
    cabecalho = ", ".join(variaveis) if variaveis else ", ".join(
        f"col{i+1}" for i in range(len(resultados[0]))
    )
    header = "| " + " | ".join(cabecalho.split(", ")) + " |"
    separador = "|" + "---|" * len(cabecalho.split(", "))
    linhas = [
        "| " + " | ".join(formatar_celula(c) for c in row) + " |"
        for row in resultados
    ]
    return "\n".join([header, separador, *linhas])


def executar_consultas(consultas: list[Consulta]) -> str:
    blocos = []
    for consulta in consultas:
        resultados = list(default_world.sparql(PREFIXOS + consulta.sparql))
        variaveis = extrair_variaveis(consulta.sparql)
        blocos.append(
            "\n".join(
                [
                    f"## {consulta.cq}: {consulta.descricao}",
                    "",
                    "```sparql",
                    consulta.sparql.strip(),
                    "```",
                    "",
                    formatar_tabela(variaveis, resultados),
                ]
            )
        )
    return "\n\n".join(blocos)


def main() -> None:
    carregar_ontologia(ONTOLOGIA_PATH)
    saida = "# Resultados SPARQL\n\n" + executar_consultas(CONSULTAS)
    print(saida)
    with open(SAIDA_PATH, "w", encoding="utf-8") as f:
        f.write(saida)


if __name__ == "__main__":
    main()

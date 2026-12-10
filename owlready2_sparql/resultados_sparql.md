# Resultados SPARQL

## CQ1/CQ2: Quais são os critérios éticos (tipos) considerados e como se classificam?

```sparql
SELECT ?criterio ?rotulo WHERE {
            ?criterio rdfs:subClassOf :EthicalCriterion .
            ?criterio rdfs:label ?rotulo .
            FILTER(lang(?rotulo)='pt')
            FILTER(?criterio IN (:Transparency, :Fairness, :Privacy, :Accountability))
        } ORDER BY ?rotulo
```

| criterio | rotulo |
|---|---|
| Fairness | Equidade |
| Privacy | Privacidade |
| Accountability | Responsabilização |
| Transparency | Transparência |

## CQ3: Qual instrumento normativo estabelece cada critério?

```sparql
SELECT ?criterio ?instrumento WHERE {
            ?c :establishes_1 ?i .
            ?c rdfs:label ?criterio .
            ?i rdfs:label ?instrumento .
            FILTER(lang(?criterio)='pt' && lang(?instrumento)='pt')
        } ORDER BY ?criterio
```

| criterio | instrumento |
|---|---|
| Equidade (critério) | NIST AI Risk Management Framework 1.0 |
| Privacidade (critério) | Lei Geral de Proteção de Dados (Lei 13.709/2018) |
| Transparência (critério) | NIST AI Risk Management Framework 1.0 |

## CQ4: O instrumento que estabelece o critério é legislação ou framework? (via classes definidas)

```sparql
SELECT ?criterio ?origem WHERE {
            ?c a ?o .
            ?c rdfs:label ?criterio .
            ?o rdfs:label ?origem .
            FILTER(?o IN (:LegislationBasedCriterion, :FrameworkBasedCriterion))
            FILTER(lang(?criterio)='pt' && lang(?origem)='pt')
        } ORDER BY ?criterio
```

| criterio | origem |
|---|---|
| Equidade (critério) | Critério de origem em framework |
| Privacidade (critério) | Critério de origem legal |
| Transparência (critério) | Critério de origem em framework |

## CQ6: Em qual domínio cada software gerado por IA é aplicado?

```sparql
SELECT ?software ?dominio WHERE {
            ?d :appliedIn ?s .
            ?s rdfs:label ?software .
            ?d rdfs:label ?dominio .
            FILTER(lang(?software)='pt' && lang(?dominio)='pt')
        } ORDER BY ?software
```

| software | dominio |
|---|---|
| Software de triagem clínica (fictício) | Domínio saúde |
| Software gerador de posts (fictício) | Domínio geração de conteúdo |

## CQ7: Quais critérios são aplicáveis a cada domínio?

```sparql
SELECT ?dominio ?criterio WHERE {
            ?d :applicableIn ?c .
            ?d rdfs:label ?dominio .
            ?c rdfs:label ?criterio .
            FILTER(lang(?dominio)='pt' && lang(?criterio)='pt')
        }
```

| dominio | criterio |
|---|---|
| Domínio saúde | Privacidade (critério) |

## CQ8/CQ9: Quais softwares foram avaliados como não conformes (resultado 'Violado')? (classe definida NonConformingSoftware, inferida)

```sparql
SELECT ?software WHERE {
            ?s a :NonConformingSoftware .
            ?s rdfs:label ?software .
            FILTER(lang(?software)='pt')
        }
```

| software |
|---|
| Software de triagem clínica (fictício) |

## CQ9: Qual é o resultado da avaliação de conformidade de cada software?

```sparql
SELECT ?software ?resultado WHERE {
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
        } ORDER BY ?software
```

| software | resultado |
|---|---|
| Software de triagem clínica (fictício) | Violado |
| Software gerador de posts (fictício) | Cumprido |

## CQ10: Quais agentes avaliaram cada software? (analista de qualidade e comitê de ética)

```sparql
SELECT ?software ?avaliador WHERE {
            ?a a :ComplianceAssessment .
            ?a gufo:mediates ?s .
            ?s gufo:wasCreatedIn ?z .
            ?a ?p ?av .
            FILTER(?p IN (:complianceAssessmentHasQualityAnalyst, :complianceAssessmentHasEthicsCommittee))
            ?s rdfs:label ?software .
            ?av rdfs:label ?avaliador .
            FILTER(lang(?software)='pt' && lang(?avaliador)='pt')
        } ORDER BY ?software ?avaliador
```

| software | avaliador |
|---|---|
| Software de triagem clínica (fictício) | Analista de qualidade 1 |
| Software de triagem clínica (fictício) | Comitê de ética 1 |
| Software gerador de posts (fictício) | Analista de qualidade 1 |

## CQ11: Qual é o nível de risco de cada IA generativa?

```sparql
SELECT ?ia ?risco WHERE {
            ?r gufo:inheresIn ?g .
            ?g a :GenerativeAI .
            ?g rdfs:label ?ia .
            ?r a ?cls .
            ?cls rdfs:subClassOf :RiskLevel .
            ?cls rdfs:label ?risco .
            FILTER(lang(?ia)='pt' && lang(?risco)='pt')
        } ORDER BY ?ia
```

| ia | risco |
|---|---|
| IA generativa Alfa (fictícia) | Alto |
| IA generativa Beta (fictícia) | Baixo |

## CQ11b: Quais IAs generativas são de risco alto ou crítico? (classe definida HighRiskGenerativeAI, inferida)

```sparql
SELECT ?ia WHERE {
            ?g a :HighRiskGenerativeAI .
            ?g rdfs:label ?ia .
            FILTER(lang(?ia)='pt')
        }
```

| ia |
|---|
| IA generativa Alfa (fictícia) |

## CQ12: Qual IA generativa gerou cada software?

```sparql
SELECT ?software ?ia WHERE {
            ?g a :GenerativeAI .
            ?g gufo:participatedIn ?e .
            ?s gufo:wasCreatedIn ?e .
            ?s rdfs:label ?software .
            ?g rdfs:label ?ia .
            FILTER(lang(?software)='pt' && lang(?ia)='pt')
        } ORDER BY ?software
```

| software | ia |
|---|---|
| Software de triagem clínica (fictício) | IA generativa Alfa (fictícia) |
| Software gerador de posts (fictício) | IA generativa Beta (fictícia) |
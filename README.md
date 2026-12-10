# AI System Validation Ontology

Ontologia de fundamentação (OntoUML/UFO) para validação ética e de conformidade de sistemas de IA generativa — projeto de mestrado.

![AI System Validation View](<diagrams/AI System Validation View.jpg>)

## Estrutura

- `diagrams/` — views exportadas do modelo (OntoUML):
  - `AI System Validation View.jpg` — visão completa do modelo, com os padrões aplicados (SubKind, Category, Phase, Mode).
  - `Evaluation Agent View.jpg` — Agente Avaliador (*Appraiser*), Profissional, Organização e seus papéis.
  - `Ethical Criteria View.jpg` — tipos de critério ético e instrumentos normativos.
  - `Compliance Analysis Results View.jpg` — resultado da avaliação de conformidade.
  - `Domain Software View.jpg` — domínios de aplicação do software gerado por IA.
- `model/` — modelo e ontologia:
  - `AI System Ethics Validation Ontology.json` — exportação JSON (OntoUML Schema, via ontouml-js/OLED ou ferramenta equivalente).
  - `AI System Ethics Validation Ontology.ttl` — exportação gUFO original (OWL/Turtle), gerada a partir do modelo OntoUML. **Contém 33 classes insatisfatíveis** (ver [Modelo OWL v2](#modelo-owl-v2)); mantida como registro da exportação.
  - `AI_System_Ethics_Validation_Ontology_v2.ttl` / `.rdf` — **ontologia OWL v2 corrigida**: sem problemas lógicos, com classes definidas, anotações e indivíduos ilustrativos.
- `docs/` — documentação complementar:
  - `Documento de Especificação de Requisitos (v2).pdf` — **ORSD v2** (atualizado conforme feedbacks do professor).
  - `Relatorio_Validacao_OWL.md` — diagnóstico da exportação original e verificação dos critérios da atividade "Modelo OWL".
- `sparql/` — consultas SPARQL das questões de competência (para colar no Protégé) e seus resultados:
  - `consultas.rq` — as 11 consultas.
  - `Consultas_SPARQL_e_Resultados.md` — consultas com descrição e resultados.
- `owlready2_sparql/` — execução das consultas com OwlReady2 (HermiT):
  - `consultas_owlready2.py` — carrega a ontologia, roda o reasoner e executa as consultas.
  - `reasoning_copy.owl` — cópia da ontologia usada só para raciocínio (ver [Consultas SPARQL](#consultas-sparql)).
  - `resultados_sparql.md` — resultados gerados pelo script, em tabelas.

## Documentação

- **ORSD v2** — [`docs/Documento de Especificação de Requisitos (v2).pdf`](<docs/Documento de Especificação de Requisitos (v2).pdf>). Contém: propósito; escopo (ontologia de **domínio**, nível de referência OntoUML/UFO e nível operacional OWL 2 + SPARQL, abrangência e fora do escopo); linguagens de especificação e implementação (OntoUML, gUFO, OWL 2, SPARQL, OWLready2/Python); **usuários pretendidos**; casos de uso UC1–UC5; requisitos não funcionais, incluindo os **requisitos FAIR** (*findable, accessible, interoperable, reusable*); requisitos funcionais como **12 questões de competência (CQ1–CQ12)**, derivadas da literatura (AIRO, AI-EO, ObRE, TAIMM) e ainda sem validação com stakeholders; pré-glossário (44 termos); referências.
- **ORSD v1** (versão anterior): [documento no Google Docs](https://docs.google.com/document/d/1ffh350ql3VRR-RyRwtUG0XIKUOtVKItY-1K3-VgVsHA/edit?usp=sharing) (CQ1–CQ6, RNF1–RNF3).

## Sobre o modelo

Ontologia baseada em UFO (Unified Foundational Ontology), com elementos nomeados em inglês. Principais conceitos:

- **Generative AI** — participa da **Software Generation** (evento), que cria o **AI-Generated Software**.
- **AI-Generated Software** — particionado nas fases **Compliant** / **Non-Compliant** (*Software-Evaluation*, disjunto e completo).
- **Risk Level** — modo que caracteriza a Generative AI, especializado em **Critical**, **High**, **Medium** e **Low** (*Defined-Risk-Level*, completo, sobreposto).
- **Compliance Assessment** — relator central: o Appraiser *performs* a avaliação, que *evaluates* o AI-Generated Software, *uses* Ethical Criteria e *classifies* a Generative AI.

### Agente Avaliador

**Appraiser** — categoria particionada em **Professional** e **Organization** (*Agent-Evaluator-Type*, disjunto e completo):

- Professional: papéis **Software Developer**, **Software Engineer**, **Quality Analyst** (disjunto, incompleto).
- Organization: papéis **Regulatory Body**, **Ethics Committee**, **Governance Team** (disjunto, incompleto).

Cada papel avaliador tem relação material com a Compliance Assessment (Relational Dependence Pattern).

![Evaluation Agent View](<diagrams/Evaluation Agent View.jpg>)

### Critério Ético

- **Ethical Criterion** — particionado nos subkinds **Transparency**, **Fairness**, **Privacy** e **Accountability** (*Ethical-Criteria-Types*, disjunto e completo).
- **Normative Instrument** — particionado em **Legislation** e **Framework** (*Normative-Instrument*, disjunto e completo); *establishes* Ethical Criteria.
- **Normative Act** — relator que media os papéis **Established Criterion** (de Ethical Criterion) e **Issuing Instrument** (de Normative Instrument).

![Ethical Criteria View](<diagrams/Ethical Criteria View.jpg>)

### Resultado da Conformidade

**Compliance Result** — modo (*mode*) que *deriva de* (*derived from*) uma Compliance Assessment e *valida* (*to validate*) o AI-Generated Software; particionado nas fases **Fulfilled** / **Violated** (*Result-Compliance*, disjunto e completo).

![Compliance Analysis Results View](<diagrams/Compliance Analysis Results View.jpg>)

### Domínio

**Domain** — *roleMixin* que é componente (*componentOf*, relação *applies*) do AI-Generated Software. Particionado (*Domain-Types*, disjunto e completo) nos papéis:

- **Industry** (kind; *Industry-Types*, disjunto, incompleto): **Healthcare**, **Financial**, **Legal**, **Education**.
- **General** (kind; *General-Types*, completo, sobreposto): **Software Development**, **Task Automation**, **Audiovisual**, **Content Generation**.

Relatores do domínio:

- **Criterion Applicability** — media Domain e **Applicable Criterion** (subkind de Ethical Criterion), que é *applicable in* um Domain.
- **Domain Application** — media Domain e **Applied Software** (subkind de AI-Generated Software), que é *applied in* um Domain.

![Domain Software View](<diagrams/Domain Software View.jpg>)

## gUFO

O modelo OntoUML é exportado para OWL alinhado ao [gUFO](https://nemo-ufes.github.io/gufo/) (versão leve e operacional da UFO em OWL), em `model/AI System Ethics Validation Ontology.ttl`.

Mapeamento dos estereótipos OntoUML usados para os tipos gUFO:

| Estereótipo OntoUML | Tipo gUFO | Conceitos do modelo |
| --- | --- | --- |
| Kind | `gufo:Kind` (subClassOf `gufo:FunctionalComplex`) | Generative AI, AI-Generated Software, Ethical Criterion, Normative Instrument, Professional, Organization, Industry, General |
| Category | `gufo:Category` | Appraiser |
| RoleMixin | `gufo:RoleMixin` | Domain |
| SubKind | `gufo:SubKind` | Framework, Legislation, Critical, High, Medium, Low, Transparency, Fairness, Privacy, Accountability, Applicable Criterion, Applied Software |
| Phase | `gufo:Phase` | Compliant, Non-Compliant (fases de AI-Generated Software); Fulfilled, Violated (fases de Compliance Result) |
| Role | `gufo:Role` | Software Developer, Software Engineer, Quality Analyst (papéis de Professional); Regulatory Body, Ethics Committee, Governance Team (papéis de Organization); Established Criterion, Issuing Instrument; Healthcare, Financial, Legal, Education, Software Development, Task Automation, Audiovisual, Content Generation (papéis de Domain) |
| Mode | `gufo:Kind` (subClassOf `gufo:IntrinsicMode`) | Compliance Result, Risk Level |
| Relator | `gufo:Kind` (subClassOf `gufo:Relator`) | Compliance Assessment, Normative Act, Criterion Applicability, Domain Application |
| Event | `gufo:EventType` (subClassOf `gufo:Event`) | Software Generation |

Relações do diagrama e sua exportação:

- **Material** (ex.: *establishes*, *uses*, *to validate*, *applicable in*, *applied in*, relações entre Compliance Assessment e os papéis avaliadores) → `owl:ObjectProperty` tipada com `gufo:MaterialRelationshipType`.
- **Mediation** → restrições sobre `gufo:mediates`.
- **Characterization** → restrições sobre `gufo:inheresIn` (Risk Level inere em Generative AI).
- **Participation** / **Creation** → restrições sobre `gufo:participatedIn` e `gufo:wasCreatedIn` (Generative AI participa da Software Generation, que cria o AI-Generated Software).
- **Generalization sets** disjuntos/completos → `owl:AllDisjointClasses` e `owl:equivalentClass` com `owl:unionOf`.
- **ComponentOf** (Domain *applies* AI-Generated Software) não é exportada como restrição pela ferramenta; fica representada apenas no JSON/diagrama.

> Nota: alguns nomes de elementos no Visual Paradigm têm TAB inicial ou quebra de linha final (ex. `"\tRisk Level"`, `"Applied Software\n"`), que a exportação leva para os `name` do JSON e os `rdfs:label` do TTL. Esses espaços foram removidos nos dois arquivos. Ao reexportar, repetir a correção ou ajustar os nomes no modelo.

## Modelo OWL v2

IRI da ontologia: `http://www.semanticweb.org/netop/ontologies/2026/11/ai-ethics-validation-ontology` (importa o gUFO).

### Problemas encontrados na exportação original

O reasoner (HermiT e Pellet) acusou **33 classes insatisfatíveis** em `model/AI System Ethics Validation Ontology.ttl` (ex.: AI-Generated Software, Generative AI, Compliance Assessment, Appraiser, Domain e subclasses). A causa eram três restrições com a relação do gUFO na direção errada:

- `Appraiser ⊑ gufo:mediates some ComplianceAssessment` — `mediates` tem domínio `gufo:Relator`; o correto é `inverse(gufo:mediates)`.
- `GenerativeAI ⊑ gufo:inheresIn min 1 RiskLevel` — `inheresIn` tem domínio `gufo:Aspect`; o correto é `inverse(gufo:inheresIn)`.
- `RiskLevel ⊑ inverse(gufo:inheresIn) exactly 1 GenerativeAI` — invertida; o correto é `gufo:inheresIn exactly 1 GenerativeAI`.

Removendo apenas essas restrições, o reasoner passa a 0 classes insatisfatíveis. **Se o modelo no Visual Paradigm não for corrigido, uma nova exportação reintroduz o erro.**

### O que a v2 acrescenta

- **Correções** das três restrições acima.
- **Disjunções** adicionais: Compliant/Non-Compliant, Fulfilled/Violated, níveis de risco e Industry/General.
- **10 classes definidas** (`owl:equivalentClass` com restrições), sem estereótipo OntoUML correspondente: `HighRiskGenerativeAI`, `AssessedSoftware`, `ViolatingAssessment`, `NonConformingSoftware`, `EthicsCommitteeAssessment`, `LegislationBasedCriterion`, `FrameworkBasedCriterion`, `RegulatedDomain`, `GeneralPurposeDomain`, `IndividualAppraiser`. O reasoner as usa para classificar classes primitivas (ex.: Healthcare, Financial, Legal, Education em `RegulatedDomain`) e indivíduos (ex.: o software de triagem em `NonConformingSoftware`).
- **Anotações**: rótulos em português e inglês e `rdfs:comment` em todas as classes e propriedades; metadados da ontologia (título, descrição, criador, versão).
- **Indivíduos ilustrativos** (fictícios): duas IAs generativas, dois softwares, avaliações e resultados, domínios de saúde e geração de conteúdo, critérios e instrumentos (LGPD, NIST AI RMF).
- **Rótulos** limpos (sem TAB ou quebra de linha).

### Validação

| Critério da atividade | Situação |
| --- | --- |
| Serialização OntoUML → gUFO → OWL | Atendido (importa o gUFO) |
| Classes primitivas e definidas | Atendido |
| Definidas classificam primitivas ou instâncias | Atendido |
| Anotações das classes | Atendido |
| ≥ 5 questões do ORSD em SPARQL, com resultados | 11 consultas em `sparql/` e `owlready2_sparql/` |
| Sem problemas lógicos após o reasoner | Consistente, 0 classes insatisfatíveis (HermiT e Pellet) |

### Consultas SPARQL

As consultas cobrem CQ1–CQ4 e CQ6–CQ12. Algumas (CQ4, CQ8/CQ9, CQ11b) dependem das classes definidas e só retornam resultado com o reasoner ligado. Para reexecutá-las com o OwlReady2 (requer Python 3, Java e `pip install owlready2`):

```
cd owlready2_sparql
python consultas_owlready2.py
```

O script gera `resultados_sparql.md` na mesma pasta. `owlready2_sparql/reasoning_copy.owl` é uma cópia usada só para raciocínio (gUFO embutido, `xsd:date` trocado por `xsd:dateTime` porque o HermiT não aceita `xsd:date`, e partições `disjointUnionOf` do gUFO expandidas). A ontologia oficial é a de `model/`.

### Limitações conhecidas

- O modelo não liga o resultado a um critério específico: a CQ8 é respondida só no nível do software. A CQ5 (critérios equivalentes entre instrumentos) não é respondível.
- As CQs vêm da literatura; falta validá-las com stakeholders.
- Os indivíduos são ilustrativos, não avaliações reais.
- O IRI ainda não é persistente e não há licença definida (relevante para FAIR).

## Visualização (WebVOWL)

A exportação gUFO pode ser explorada interativamente no [WebVOWL](https://service.tib.eu/webvowl/): [`AI System Ethics Validation Ontology.ttl` no WebVOWL](https://service.tib.eu/webvowl/#file=AI%20System%20Ethics%20Validation%20Ontology.ttl).

## JSON (OntoUML Schema)

`model/AI System Ethics Validation Ontology.json` é a exportação nativa do modelo no formato [ontouml-schema](https://github.com/OntoUML/ontouml-schema), usado pelo OntoUML Plugin / ontouml-js para representar o projeto de forma estruturada e independente de ferramenta.

Estrutura do arquivo:

- `Project` (raiz): `id`, `name`, `description`, `type`, `model`, `diagrams`.
- `model`: `Package` contendo `contents`, a lista de elementos do diagrama — classes (`Class`) com seus estereótipos (`kind`, `subkind`, `phase`, `role`, `relator`, `category`, `mode`, `event`, etc.), generalizações, relações e generalization sets.
- `diagrams`: representação visual das 5 views (posição, forma e estilo dos elementos), usada para reconstruir os diagramas na ferramenta de modelagem.

Esse JSON é a fonte de verdade estrutural do modelo — a partir dele são gerados tanto os diagramas (`diagrams/`) quanto a exportação gUFO (`.ttl`).

## Ferramentas

- Modelagem: OntoUML (Visual Paradigm / OntoUML Plugin).
- Exportação para gUFO: ontouml-js ou OLED.
- Edição e raciocínio OWL: Protégé (Pellet, HermiT).
- Consultas e scripts: SPARQL, Python, OwlReady2.

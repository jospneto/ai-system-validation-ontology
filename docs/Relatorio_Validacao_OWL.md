# Validação do modelo OWL (atividade final) — ontologia de conformidade ética de software gerado por IA

## 1. Diagnóstico do arquivo exportado (versão original, Protégé)
- Importação do gUFO: correta (`owl:imports <http://purl.org/nemo/gufo#>`, tipos `gufo:Kind`, `Role`, `Phase`, `Relator`, `IntrinsicMode`, `EventType`).
- **Reasoner (HermiT, gUFO incluído): 33 classes insatisfatíveis** (equivalentes a `owl:Nothing`), entre elas AIGeneratedSoftware, GenerativeAI, ComplianceAssessment, Appraiser, Professional, Organization, Domain, RiskLevel e todas as subclasses.
- Causa-raiz (confirmada por ablação: removendo só estes 3 axiomas, restam 0 insatisfatíveis):
  1. `Appraiser ⊑ gufo:mediates some ComplianceAssessment`. No gUFO, `mediates` tem domínio `gufo:Relator`; Appraiser é `FunctionalComplex` (Object), disjunto de Relator. Direção correta: `inverse(gufo:mediates)`.
  2. `GenerativeAI ⊑ gufo:inheresIn min 1 RiskLevel`. `inheresIn` tem domínio `gufo:Aspect`; GenerativeAI é Object. Direção correta: `inverse(gufo:inheresIn)`.
  3. `RiskLevel ⊑ inverse(gufo:inheresIn) exactly 1 GenerativeAI`: também invertida; o correto é `inheresIn exactly 1 GenerativeAI`.
  O restante (AIGeneratedSoftware, SoftwareGeneration, ComplianceAssessment, Domain etc.) caía em cadeia por depender dessas classes.
- Outros achados: rótulos com tabulação/quebra de linha (ex.: "\tRisk Level"); nenhum `rdfs:comment`; sem classes definidas com restrição (só uniões); sem indivíduos; propriedades `complianceAssessmentHas*` sem rótulo; `establishes` e `establishes_1` com o mesmo rótulo; sem disjunções entre Compliant/NonCompliant, Fulfilled/Violated, níveis de risco e Industry/General.

## 2. Versão corrigida (`AI_System_Ethics_Validation_Ontology_v2`)
| Critério da atividade | Situação |
|---|---|
| Serialização OntoUML → gUFO → OWL | Atendido (importa gUFO) |
| Classes primitivas e definidas | Atendido: 10 classes definidas (`equivalentClass` com restrições) |
| Definidas classificam primitivas ou instâncias | Atendido: o reasoner classifica Healthcare/Financial/Legal/Education em `RegulatedDomain`, Professional/SoftwareDeveloper/SoftwareEngineer/QualityAnalyst em `IndividualAppraiser`, General ≡ `GeneralPurposeDomain`; e classifica instâncias em `NonConformingSoftware`, `HighRiskGenerativeAI`, `LegislationBasedCriterion` etc. |
| Anotações | Atendido: rótulos pt/en e `rdfs:comment` em todas as classes e propriedades; metadados da ontologia (título, descrição, criador, versão) |
| ≥ 5 consultas SPARQL com resultados | Atendido: 11 consultas (CQ1–CQ4, CQ6–CQ12), ver `Consultas_SPARQL_e_Resultados.md` |
| Sem problemas lógicos no reasoner | HermiT: consistente, 0 classes insatisfatíveis |

## 3. Ressalvas
- **Pellet**: não consegui executá-lo aqui (erro de ambiente Java/Jena). Rode no Protégé e me envie o que ele reportar. Observação: o gUFO usa `xsd:date` em restrições de dados, fora do mapa de datatypes OWL 2; HermiT recusa isso, então validei com `xsd:date` trocado por `xsd:dateTime` somente na cópia de raciocínio (o arquivo entregue não foi alterado nisso).
- Os indivíduos (software de triagem, IAs Alfa/Beta, LGPD, NIST AI RMF) são **ilustrativos**; os dois softwares e as avaliações são fictícios.
- Lacunas do modelo: não há ligação direta entre resultado e critério (CQ8 só responde no nível do software), nem relação de equivalência entre critérios de instrumentos diferentes (CQ5 não é respondível). A CQ8 foi respondida de forma aproximada.
- Mudanças semânticas que você deve revisar no OntoUML: as 3 inversões de direção e as disjunções adicionadas (partições). Se o modelo no Visual Paradigm continuar com a direção antiga, uma nova exportação reintroduz o erro.
- IRI atualizada para a definida por você (`http://www.semanticweb.org/netop/ontologies/2026/11/ai-ethics-validation-ontology`). Para FAIR (F1/A1) convém um IRI persistente e licença (não defini nenhuma).

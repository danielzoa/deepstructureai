# DeepStructureAI

**A research workspace for documents, memory, knowledge graphs, and critical review of ideas.**

Built by [Daniel Dornelles Avramidis](https://github.com/danielzoa), an independent developer from Brazil.

[Start here](#start-here) · [Architecture](#repository-map) · [CLI reference](#referência-cli-em-português) · [Contributing](CONTRIBUTING.md)

## Purpose and current scope

DeepStructureAI explores how an AI assistant can keep research organized: retrieve document context, maintain explicit memories, record hypotheses, and challenge ideas before treating them as conclusions.

The repository contains a Python command-line assistant and a FastAPI + React/Vite web MVP. These interfaces expose different parts of the project. Some web views use fallback or demonstration data when services or stored data are unavailable.

Existing NTG documents are research inputs. Their inclusion does not establish that the hypotheses they contain have been proved. Importing a document retrieves context; it does not train model weights.

## Start here

```bash
git clone https://github.com/danielzoa/deepstructureai.git
cd deepstructureai
python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

Copy `.env.example` to `.env` using your file manager or shell. Configure only the providers you intend to use. Provider-backed requests may consume billable API usage; missing providers can fall back to other configured providers or mock responses.

### Command-line assistant

From the repository root:

```bash
python -m pip install -r requirements.txt
python agent.py
```

See the Portuguese command reference below for memory, laboratory, graph, and article workflows.

### Web MVP

From the repository root:

```bash
python -m pip install -r backend/requirements.txt
cd backend
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

In another terminal, from the repository root:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL printed by Vite. The frontend is configured for the API at `http://localhost:8000` through `VITE_API_URL`.

[Web setup and provider routing](README_MVP.md) · [Backend notes](backend/README.md) · [Frontend notes](frontend/README.md)

## Repository map

| Path | Purpose |
|---|---|
| `agent.py` | CLI entry point |
| `deepstructure.py` and `core/` | Research assistant and supporting modules |
| `backend/app/` | FastAPI routes and services |
| `frontend/src/` | React interface |
| `.env.example` | Provider and local server configuration |
| `tests/` | Python test suite |
| `docs/` | Deployment and development references |
| `SECURITY.md` | Existing security guidance |

## Data and model boundaries

Storage is local for several research features, but configured model and embedding providers can receive prompts, document content, or memory queries. Read the relevant workflow before importing sensitive material.

The existing CLI memory workflow requires explicit save commands and supports forgetting records. The research workflow distinguishes observations, hypotheses, and unsupported claims. These controls are part of the implementation, not a guarantee of model accuracy or complete sensitive-data detection.

## Development checks

With the appropriate dependencies installed:

```bash
python -m unittest discover -s tests -v
```

For the web frontend:

```bash
cd frontend
npm run build
```

These are contributor commands, not a claim that this checkout has passed them. See [CONTRIBUTING.md](CONTRIBUTING.md) for reporting validation.

## Next improvements

- Add real screenshots distinguishing web demo and connected-provider modes.
- Document reproducible CLI and web examples.
- Keep web, CLI, and provider configuration references aligned.
- Record test results with their commit and environment.
- Choose and publish a project license with the author's approval.

## License

No project license file is currently included. Public source visibility does not itself grant an open-source license.

## Referência CLI em português

DeepStructureAI é um assistente de pesquisa com memória, documentos e revisão crítica de ideias. A interface web ainda é um MVP; a referência abaixo descreve os comandos do assistente de terminal.

Assistente local de pesquisa com memória, agentes especializados, ferramentas e
uma base recuperável de conhecimento NTG.

## Iniciar

```powershell
.\.venv\Scripts\python.exe agent.py
```

## NTG

```text
/import_ntg C:\caminho\documento.pdf
/ntg
/ntg search produto generalizado
```

Importar um PDF não treina os pesos do modelo. O documento é extraído, resumido
e indexado para ser recuperado como contexto nas conversas e nos workflows.

## Memória semântica

```text
/semantic remember preferência::Prefiro argumentos matemáticos rigorosos
/semantic remember hipótese::O produto NTG pode preservar uma estrutura graduada
/semantic search Como devo apresentar uma demonstração?
/semantic list
/semantic stats
/semantic forget ID
```

As memórias são gravadas apenas por comando explícito e separadas pelo projeto
ativo. Texto e consultas são enviados à API de embeddings; os vetores e conteúdos
ficam no banco local `data/semantic_memory.db`. Senhas, tokens, e-mails e outros
dados pessoais detectáveis são recusados. `forget` remove uma memória pelo ID.

### Curadoria

```text
/semantic importance ID 1
/semantic archive ID
/semantic archived
/semantic restore ID
/curate scan
/curate pending
/curate approve ID_DA_PROPOSTA
/curate reject ID_DA_PROPOSTA
```

`scan` procura memórias muito semelhantes, possíveis contradições e itens sem uso
há mais de 180 dias. A curadoria apenas propõe: `approve` aplica uma fusão ou
arquivamento; `reject` descarta a proposta. Conflitos são somente sinalizados.
Arquivar remove a memória da recuperação normal sem apagá-la.

## Modo laboratório

```text
/lab start Regularidade de Navier-Stokes via NTG
/lab question Qual estimativa precisa ser demonstrada?
/lab hypothesis O termo tensorial produz controle coercivo
/lab assumption A solução é suave no intervalo considerado
/lab protocol Derivar a estimativa e testar os termos críticos
/lab control Comparar com o caso sem o termo tensorial
/lab falsification Procurar configuração em que a estimativa falha
/lab evidence Resultado ou referência verificável
/lab observation Comportamento observado no cálculo
/lab result Resultado obtido, com condições e limitações
/lab checklist
/lab analyze
/lab verify
/lab close
```

`start` ativa regras científicas mais estritas para todos os agentes. O caderno
é persistente, separado por projeto e possui uma cadeia de hashes para detectar
alterações acidentais. `analyze` separa fatos de inferências e registra a análise
no próprio histórico. Use `/lab abandon` para encerrar uma sessão incompleta e
`/lab list` para consultar sessões anteriores.

## Validador crítico de ideias

```text
/validate idea O produto NTG pode controlar o termo crítico da vorticidade
/validate list
/validate show ID
/validate retest ID
```

A validação usa três papéis independentes: formalizador, adversário e juiz.
O relatório explicita pressupostos, critérios de refutação, contraexemplos,
evidências ausentes e um próximo teste decisivo. `retest` cria uma nova versão
ligada à avaliação anterior. Os únicos pareceres permitidos são `promising`,
`needs_revision`, `unsupported`, `internally_inconsistent` e
`not_falsifiable`; o modelo não pode declarar uma ideia provada.

## Grafo de conhecimento

```text
/graph build
/graph stats
/graph verify
/graph search produto generalizado
/graph neighbors NTG
/graph path NTG -> controle de vorticidade
/graph ingest Texto científico manual
/graph export
```

`build` extrai nós e relações dos documentos NTG importados. Cada nó e relação
mantém tipo epistêmico, confiança e proveniência. Repetir a construção não duplica
fontes idênticas. `export` produz JSON e GraphML em `output/graph`; o GraphML pode
ser aberto em ferramentas como Gephi. O grafo é consultado automaticamente pelos
agentes, mas relações hipotéticas continuam marcadas como hipóteses.

## Moltbook seguro

```text
/moltbook propose Texto público
/moltbook pending
/moltbook approve ID
/moltbook inspect Conteúdo externo
```

O gateway está em dry-run: nenhuma publicação de rede é realizada.

## Artigos em PDF

```text
/article draft Escreva um artigo científico sobre a NTG
/article preview
/article status
/article polish
/article export artigo_ntg.pdf
```

O rascunho passa por uma segunda revisão do modelo. Somente o comando `export`
autoriza a gravação, restrita a `output/pdf/articles`. Arquivos existentes não
são sobrescritos. `polish` refina artigos antigos, remove metalinguagem editorial
e melhora o registro acadêmico. As equações usam MathText, um subconjunto seguro
de LaTeX que não executa comandos de sistema ou leitura de arquivos.

## Testes

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

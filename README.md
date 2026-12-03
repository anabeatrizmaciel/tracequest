<div align="center">

# 🔎 TraceQuest

**Uma jornada de investigação pela rastreabilidade de software.**

Plataforma educacional gamificada para aprender a relacionar requisitos, casos de teste e evidências de cobertura.

![React](https://img.shields.io/badge/React-18-61DAFB?style=flat-square&logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-6-646CFF?style=flat-square&logo=vite&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5-092E20?style=flat-square&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![AP2](https://img.shields.io/badge/Projeto_acadêmico-AP2-7957B5?style=flat-square)

[Sobre](#sobre-o-projeto) · [Funcionalidades](#funcionalidades) · [Instalação](#como-executar) · [Arquitetura](#arquitetura) · [Testes](#testes-e-avaliação) · [Equipe](#equipe)

</div>

---

## Sobre o projeto

O **TraceQuest** é uma solução educacional desenvolvida na disciplina de **Informática Aplicada à Educação I**, do curso de Sistemas de Informação da Universidade do Estado do Amazonas (UEA).

A ferramenta aborda conceitos de Engenharia de Software por meio de uma narrativa de investigação: requisitos são pistas, casos de teste são evidências e cada missão propõe um desafio de raciocínio. O estudante analisa os comportamentos esperados de um sistema, identifica as relações entre seus artefatos e recebe feedback explicativo sobre as decisões tomadas.

O objetivo é aproximar a teoria da prática, favorecendo a aprendizagem ativa e oferecendo ao docente recursos para elaborar atividades, acompanhar o desempenho e identificar dificuldades da turma.

> **A proposta:** aprender não apenas *qual* caso de teste está relacionado a um requisito, mas *por que* ele é adequado e *o que* ainda precisa ser testado.

## Objetivos educacionais

- Compreender a relação entre requisitos funcionais (RF) e casos de teste (CT).
- Identificar situações de cobertura completa, parcial ou inexistente.
- Reconhecer comportamentos de requisitos que ainda não possuem evidências de teste.
- Desenvolver o raciocínio crítico sobre a adequação de casos de teste.
- Utilizar o feedback para revisar respostas e consolidar conhecimentos.
- Apoiar o acompanhamento formativo da aprendizagem pelo docente.

**Público-alvo:** estudantes de Computação e docentes de disciplinas de Engenharia de Software, Engenharia de Requisitos e Testes de Software.

## Funcionalidades

### 🎒 Estudante

| Recurso | Descrição |
| --- | --- |
| Acesso e cadastro | Criação de conta e autenticação na área de estudante. |
| Início e trilha | Resumo do progresso, próxima missão, XP, sequência de estudos e conquistas. |
| Missões | Busca, consulta de objetivos, desbloqueio sequencial e continuidade de atividades. |
| Desafios interativos | Associação RF ↔ CT, análise de cobertura e identificação de evidências ausentes. |
| Feedback formativo | Explicações sobre erros e acertos, quantidade de relações corretas e orientações para novas tentativas. |
| Nova tentativa | Preservação dos vínculos corretos durante o fluxo de feedback e correção. |
| Revisão | Prática dos desafios concluídos sem modificar a pontuação avaliativa original nem duplicar XP. |
| Progresso | Indicadores de conclusão, experiência e acertos por habilidade, com sugestões de revisão. |
| Conquistas | Marcos da jornada registrados permanentemente após serem obtidos. |

### 👩‍🏫 Docente

| Recurso | Descrição |
| --- | --- |
| Dashboard | Alunos ativos, percentual de atividades concluídas, média, dificuldades recorrentes e atividades recentes. |
| Editor de exercícios | Cadastro de enunciados, requisitos, casos de teste, resultados esperados e gabaritos. |
| Feedback personalizado | Justificativas das relações e explicações para respostas corretas e incorretas. |
| Publicação | Gerenciamento de rascunhos e exercícios publicados, com proteção de atividades que já possuem histórico. |
| Resultados | Consulta do desempenho da turma e filtro por exercício. |
| Análise individual | Pontuação, acertos de primeira, tempo, desempenho por desafio e sugestões de revisão. |
| Histórico | Consulta das respostas registradas; a API identifica tentativas posteriores ao primeiro acerto. |
| Exportação | Download do resumo dos resultados em CSV, com suporte ao filtro selecionado. |

## Como funciona a aprendizagem

O TraceQuest apresenta três tipos de desafio:

| Desafio | O que o estudante faz | Competência trabalhada |
| --- | --- | --- |
| **Conecte os rastros** | Relaciona requisitos aos casos de teste correspondentes, a partir de um exemplo resolvido. | Rastreabilidade e adequação de testes. |
| **Conserte a cobertura** | Analisa um requisito e classifica a cobertura das evidências apresentadas. | Análise de cobertura. |
| **Encontre a evidência que falta** | Escolhe o caso de teste que verifica um comportamento ainda não coberto. | Identificação de lacunas de teste. |

Os casos de teste são apresentados de forma embaralhada nos desafios de associação. Dependendo da atividade, podem existir alternativas que não pertencem ao gabarito. A correção ocorre no servidor, com base no gabarito cadastrado pelo docente.

```mermaid
flowchart LR
    A[Escolher missão] --> B[Ler requisitos e evidências]
    B --> C[Responder desafio]
    C --> D{Correção no servidor}
    D -->|Erro| E[Feedback e orientação]
    E --> C
    D -->|Acerto| F{Último desafio?}
    F -->|Não| B
    F -->|Sim| G[Concluir missão]
    G --> H[XP e progresso]
    H --> I[Revisar ou avançar]
```

### Gamificação e avaliação

A gamificação complementa a aprendizagem, sem substituir a análise do desempenho.

| Indicador | Significado |
| --- | --- |
| **XP** | Experiência concedida uma única vez pela conclusão de cada missão. |
| **Pontuação** | Desempenho nos desafios: 100 pontos no primeiro acerto, com redução de 25 por erro anterior e piso de 40 quando resolvido; desafios não resolvidos valem 0. A nota da missão é a média dos desafios. |
| **Taxa de acerto** | Percentual de respostas corretas nas tentativas avaliativas, considerando cada desafio até seu primeiro acerto. |
| **Progresso** | Percentual de missões publicadas concluídas. |
| **Sequência** | Dias consecutivos com tentativas registradas. |
| **Conquistas** | Marcos de aprendizagem desbloqueados ao atingir determinadas condições. |

As respostas de revisão continuam registradas no histórico, mas não alteram a taxa de acerto avaliativa nem a pontuação original. A conclusão da missão não concede XP em duplicidade.

### Missões de demonstração

| Missão | Nível | Desafios | XP | Estado inicial |
| --- | --- | ---: | ---: | --- |
| Primeiros Rastros | Iniciante | 1 | 100 | Publicada |
| Conectando Pontos | Intermediário | 3 | 150 | Publicada |
| Caça à Cobertura | Intermediário | 3 | 180 | Rascunho |

Novos exercícios podem ser elaborados e publicados pelo docente. Os requisitos e casos de teste apresentados nas missões são **artefatos didáticos**, não funcionalidades que o próprio TraceQuest necessariamente implementa (por exemplo, envio de e-mails de confirmação).

## Tecnologias utilizadas

| Camada | Tecnologia | Responsabilidade |
| --- | --- | --- |
| Frontend | React 18, JavaScript e React Router 6 | Componentes, navegação, estados e interação. |
| Interface | CSS, Fredoka e Nunito | Identidade visual e adaptação a diferentes tamanhos de tela. |
| Ferramenta de desenvolvimento | Vite 6 | Servidor de desenvolvimento, proxy da API e build. |
| Backend | Python e Django 5 | API JSON, autenticação, validação e regras de negócio. |
| Persistência | SQLite e Django ORM | Contas, exercícios, tentativas, sessões e conquistas. |
| Testes | Django TestCase | Testes de integração da API e regressão. |

## Arquitetura

O sistema separa a camada de apresentação da lógica de negócio e da persistência. A API utiliza JSON e autenticação por token assinado; o frontend encaminha as requisições ao Django por meio do proxy configurado no Vite durante o desenvolvimento.

```mermaid
flowchart TB
    U[Estudante ou docente] --> R[Frontend React]
    R <-->|HTTP / JSON| V[Proxy Vite /api]
    V <-->|HTTP| D[API Django]
    subgraph Backend Django
        D --> A[Autenticação e controle de perfil]
        D --> G[Correção e feedback]
        D --> S[Serviços e indicadores]
        D --> E[Validação de exercícios]
        A --> M[Django ORM]
        G --> M
        S --> M
        E --> M
    end
    M <--> DB[(SQLite)]
```

### Modelo de dados

| Entidade | Finalidade |
| --- | --- |
| `User` / `Profile` | Identificação e papel do usuário (estudante ou docente). |
| `Exercise` | Missão, conteúdo, nível, ordem, XP e estado de publicação. |
| `Requirement` | Requisitos funcionais cadastrados em um exercício. |
| `TestCase` | Casos de teste e resultados esperados. |
| `ExpectedRelation` | Relações do gabarito e respectivas justificativas. |
| `Challenge` | Desafios de associação, cobertura e evidência ausente. |
| `ExerciseSession` | Início, conclusão e XP concedido a cada estudante por exercício. |
| `Attempt` | Resposta, tipo de desafio, correção, feedback e data da tentativa. |
| `StudentAchievement` | Registro persistente de conquistas desbloqueadas. |

### Estrutura do repositório

```text
tracequest/
├── backend/
│   ├── core/
│   │   ├── management/commands/seed_demo.py
│   │   ├── migrations/
│   │   │   ├── 0001_initial.py
│   │   │   └── 0002_studentachievement.py
│   │   ├── auth.py                 # Autenticação e autorização
│   │   ├── exercises.py            # Cadastro, validação e publicação
│   │   ├── grading.py              # Correção e feedback
│   │   ├── models.py               # Entidades e persistência
│   │   ├── services.py             # Progresso, conquistas e resultados
│   │   ├── views.py                # Endpoints da API
│   │   ├── urls.py                 # Rotas da API
│   │   ├── tests.py                # Testes funcionais
│   │   └── test_ap2_regression.py   # Testes de regressão da AP2
│   ├── tracequest/                 # Configuração do Django
│   ├── manage.py
│   └── requirements.txt
├── src/
│   ├── assets/
│   ├── pages/
│   │   ├── public.jsx              # Escolha de perfil, login e cadastro
│   │   ├── student.jsx             # Jornada do estudante
│   │   └── teacher.jsx             # Área docente
│   ├── App.jsx                     # Rotas do frontend
│   ├── api.js                      # Cliente HTTP e acesso à API
│   ├── auth.jsx                    # Sessão do usuário
│   ├── components.jsx              # Componentes reutilizáveis
│   ├── main.jsx
│   ├── styles.css                  # Estilos principais
│   └── extra.css                   # Estilos complementares
├── index.html
├── iniciar.ps1                     # Inicialização automatizada no Windows
├── package.json
├── package-lock.json
├── vite.config.js
├── ROTAS.md
├── TESTE.md
├── TESTE.pdf
└── README.md
```

## Como executar

### Pré-requisitos

- Git, para clonar o repositório.
- Python 3.10 ou superior (preferencialmente 3.12, para compatibilidade com as dependências).
- Node.js 18 ou superior (preferencialmente 22 LTS ou outra versão LTS compatível) e npm.

### 1. Obter o projeto

```bash
git clone https://github.com/anabeatrizmaciel/tracequest.git
cd tracequest
```

### 2. Inicialização rápida — Windows

No PowerShell, na raiz do projeto:

```powershell
.\iniciar.ps1 -Demo
```

O script prepara o ambiente virtual Python, instala as dependências quando necessário, executa as migrações, cria os dados de demonstração e inicia os servidores do Django e do Vite.

| Comando | Comportamento |
| --- | --- |
| `.\iniciar.ps1` | Inicia a aplicação e cria os dados básicos que ainda não existem. |
| `.\iniciar.ps1 -Demo` | Inclui também uma turma e histórico de demonstração. |
| `.\iniciar.ps1 -Reset -Demo` | Apaga os dados anteriores e recria a demonstração desde o início. |

> [!WARNING]
> Use `-Reset` **somente** em um ambiente de teste que possa ser descartado. Essa opção remove contas e dados educacionais, incluindo tentativas e conquistas. Faça backup de `backend/db.sqlite3` antes de operações destrutivas.

### 3. Inicialização manual — Windows

Em um primeiro terminal, a partir da raiz:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo --demo-history
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

Em um segundo terminal, na raiz do projeto:

```powershell
npm ci
npm run dev
```

<details>
<summary>Inicialização manual no Linux ou macOS</summary>

No primeiro terminal:

```bash
cd backend
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_demo --demo-history
.venv/bin/python manage.py runserver 127.0.0.1:8000
```

Em outro terminal, na raiz:

```bash
npm ci
npm run dev
```

</details>

### 4. Acessar o TraceQuest

| Serviço | Endereço |
| --- | --- |
| Interface da aplicação | [http://localhost:5173](http://localhost:5173) |
| Backend Django | `http://127.0.0.1:8000` |
| Administração Django | [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) |

Abra o endereço informado pelo Vite no terminal se a porta padrão estiver ocupada. A rota `/api` isolada não é uma página da aplicação e pode retornar 404; utilize a interface do Vite ou os endpoints específicos.

### Contas de demonstração

A senha de todas as contas abaixo é **`tracequest`**.

| Perfil | E-mail | Disponibilidade |
| --- | --- | --- |
| Professora | `camila@uea.edu.br` | Dados básicos |
| Estudante | `ana@uea.edu.br` | Dados básicos |
| Estudante | `gabriela@uea.edu.br` | `-Demo` |
| Estudante | `pedro@uea.edu.br` | `-Demo` |
| Estudante | `lucas@uea.edu.br` | `-Demo` |

Novos estudantes podem se cadastrar na tela de login. Contas docentes são provisionadas pelo comando de demonstração ou pela administração Django. Para criar um administrador, use `python manage.py createsuperuser` no ambiente virtual e, pelo admin, configure um `Profile` com papel `teacher` para o usuário docente.

Para utilizar os dois perfis simultaneamente, abra uma das contas em uma janela anônima ou em outro perfil do navegador.

### Atualização de uma instalação existente

Após atualizar o código, preserve o arquivo `backend/db.sqlite3`. Execute as migrações antes de usar o sistema, especialmente a que cria a tabela de conquistas permanentes:

```powershell
cd backend
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py test core
```

Depois, inicie os servidores normalmente, **sem `-Reset`**.

## Rotas e API

A interface é organizada em áreas independentes, com acesso condicionado ao perfil autenticado.

| Área | Rotas principais |
| --- | --- |
| Pública | `/`, `/login/aluno`, `/login/professor` |
| Estudante | `/aluno/inicio`, `/aluno/missoes`, `/aluno/progresso`, `/aluno/conquistas` |
| Docente | `/professor/dashboard`, `/professor/exercicios`, `/professor/resultados` |

Os endpoints da API são prefixados por `/api`. Para operações autenticadas, o cliente envia o cabeçalho `Authorization: Bearer <token>`.

<details>
<summary>Consultar principais endpoints</summary>

| Método | Endpoint | Acesso |
| --- | --- | --- |
| POST | `/api/auth/login` | Público |
| POST | `/api/auth/register` | Público |
| GET | `/api/auth/me/student` | Estudante |
| GET | `/api/auth/me/teacher` | Docente |
| GET | `/api/student/home` | Estudante |
| GET | `/api/student/missions` | Estudante |
| GET | `/api/student/missions/:id` | Estudante |
| POST | `/api/student/missions/:id/start` | Estudante |
| GET | `/api/student/missions/:id/challenges/:n` | Estudante |
| POST | `/api/student/missions/:id/challenges/:n/submit` | Estudante |
| GET | `/api/student/missions/:id/challenges/:n/feedback` | Estudante |
| GET | `/api/student/missions/:id/result` | Estudante |
| GET | `/api/student/progress` | Estudante |
| GET | `/api/student/achievements` | Estudante |
| GET | `/api/teacher/dashboard` | Docente |
| GET | `/api/teacher/exercises` | Docente |
| POST | `/api/teacher/exercises/new` | Docente |
| GET / PUT | `/api/teacher/exercises/:id` | Docente |
| POST | `/api/teacher/exercises/:id/status` | Docente |
| GET | `/api/teacher/results` | Docente |
| GET | `/api/teacher/results.csv` | Docente |
| GET | `/api/teacher/students/:id` | Docente |

Substitua `:id` pelo identificador do recurso e `:n` pela ordem do desafio. Para filtrar resultados por exercício, utilize `?exercise=<id>` na listagem e na exportação CSV.

</details>

A documentação das rotas está disponível em [`ROTAS.md`](ROTAS.md).

## Testes e avaliação

### Avaliação da AP2

A avaliação da solução foi organizada considerando três dimensões: **técnica, de usabilidade e pedagógica**. O roteiro contempla autenticação, execução de missões, feedback, indicadores, cadastro de exercícios, acompanhamento docente e verificações gerais.

A documentação da AP2 reúne o planejamento, os registros da avaliação, a análise dos problemas e a priorização das melhorias. As observações de inspeção exploratória devem ser distinguidas das evidências de execução com participantes; o roteiro, por si só, não demonstra que uma tarefa foi executada.

Documentos disponíveis neste repositório:

- [`TESTE.md`](TESTE.md) — roteiro detalhado de testes manuais.
- [`TESTE.pdf`](TESTE.pdf) — roteiro de teste em PDF.
- [`backend/core/tests.py`](backend/core/tests.py) — testes automatizados de integração.
- [`backend/core/test_ap2_regression.py`](backend/core/test_ap2_regression.py) — seis cenários adicionais de regressão.

> [!NOTE]
> Os roteiros manuais originais antecedem parte dos ajustes da AP2. Ao reexecutá-los, considere as regras atuais de ordenação, persistência das conquistas e preservação de vínculos; alguns passos e resultados esperados precisam de atualização.

### Executar testes automatizados

No Windows, a partir da raiz:

```powershell
cd backend
.\.venv\Scripts\python.exe manage.py test core
```

No Linux ou macOS, dentro de `backend/`:

```bash
.venv/bin/python manage.py test core
```

Os testes existentes abrangem autenticação, isolamento de perfis, correção, progressão, XP, histórico, publicação e resultados. A suíte de regressão da AP2 inclui:

| Cenário | Comportamento esperado |
| --- | --- |
| Nova publicação | A missão é inserida após as já publicadas. |
| Missão em andamento | O acesso não é bloqueado por uma mudança de sequência. |
| Mestre da Trilha | A conquista permanece obtida após uma nova publicação. |
| Proteção do histórico | Edição e despublicação de exercícios com histórico são recusadas. |
| Publicação | A mudança de estado preserva os identificadores dos desafios. |
| Revisão | O histórico distingue as tentativas de prática sem alterar a avaliação. |

### Verificar o frontend

Na raiz do projeto:

```bash
npm ci
npm run build
```

O comando gera os arquivos estáticos em `dist/`. O build verifica a compilação, mas não substitui os testes de interação com o backend em execução.

## Melhorias incorporadas na AP2

As alterações a seguir estão presentes no código do repositório. A confirmação de seu comportamento em execução depende dos testes de regressão e do roteiro manual atualizado.

| Dimensão | Problema identificado | Ajuste no código |
| --- | --- | --- |
| Pedagógica | Feedback sem síntese do acerto | Exibição de `feedback.summary` na interface. |
| Usabilidade | Refazer conexões já corretas | Reaproveitamento dos vínculos corretos no fluxo de nova tentativa. |
| Usabilidade | Dificuldade para entender os cartões | Instruções fixas para conectar, desconectar e limpar relações. |
| Pedagógica | Conceitos pouco explícitos | Definições de RF, CT e tipos de cobertura. |
| Pedagógica | Indicadores de desempenho ambíguos | Descrições de XP, progresso, taxa de acerto e habilidades. |
| Pedagógica | Falta de orientação ao estudante | Sugestão de revisão baseada nas habilidades com menor taxa de acerto. |
| Usabilidade | Revisão pouco evidente | Identificação do modo de revisão e navegação pelos desafios da missão. |
| Usabilidade | Vínculos pouco visíveis em telas menores | Identificação textual do caso de teste vinculado. |
| Usabilidade | Perda do filtro ao voltar dos detalhes | Preservação do filtro anterior na área docente. |
| Técnica | Novas missões interferiam na trilha | Publicação ao final da sequência e preservação do acesso a atividades iniciadas. |
| Técnica | Conquistas podiam desaparecer | Persistência dos marcos em `StudentAchievement`. |
| Técnica | Edição podia comprometer o histórico | Bloqueio de alterações e despublicação de exercícios com sessões ou tentativas. |
| Técnica | Publicação recriava desafios | Alteração de estado sem reconstruir os artefatos. |
| Técnica | Revisão indistinta no histórico da API | Inclusão do atributo `isReview` nas respostas registradas. |

## Segurança e configuração

- O backend valida tokens assinados e o perfil do usuário antes de liberar as operações protegidas.
- O token tem validade configurada de sete dias e é armazenado no navegador.
- A correção dos desafios é realizada no servidor; o gabarito não é fornecido no payload inicial do desafio.
- A base SQLite é criada localmente e deve ser mantida fora do controle de versão, assim como o ambiente virtual e `node_modules`.

O projeto está configurado para desenvolvimento local. Antes de disponibilizá-lo publicamente, configure uma chave secreta própria (`TRACEQUEST_SECRET_KEY`), desative o modo de depuração (`TRACEQUEST_DEBUG=0`), ajuste `ALLOWED_HOSTS`, configure HTTPS e remova as credenciais de demonstração. O servidor de desenvolvimento do Django não é apropriado para produção.

## Limitações e trabalhos futuros

- **Relações muitos-para-muitos:** a associação atual utiliza relações um-para-um para simplificar a atividade didática. A rastreabilidade de software pode envolver múltiplos testes por requisito e vice-versa.
- **Versionamento de exercícios:** atividades com histórico são protegidas contra edição e despublicação. Um sistema de versões e duplicação assistida ainda pode ser desenvolvido.
- **Feedback e vínculos:** a recuperação dos vínculos corretos depende do contexto de navegação da tentativa no frontend; o feedback registrado pode ser consultado novamente pela API.
- **Histórico docente:** a API identifica tentativas de revisão, mas o componente de histórico ainda não exibe uma etiqueta específica para elas.
- **Análise individual:** a listagem preserva o filtro ao retornar dos detalhes, mas a análise individual continua abrangendo todos os exercícios.
- **Recuperação de senha:** não há fluxo automático de redefinição por e-mail.
- **Novas atividades:** ampliação do repertório de desafios, incluindo o tipo “Caso Suspeito” previsto no protótipo.
- **Avaliação educacional:** novas sessões com estudantes e docentes, incluindo testes de acessibilidade e de aprendizagem, podem aprofundar a validação da solução.

## Equipe

<div align="center">

| Autores |
| :---: |
| [**Ana Beatriz Maciel Nunes**](https://github.com/anabeatrizmaciel) |
| **Fernando Luiz da Silva Freire** |

**Universidade do Estado do Amazonas — UEA**  
Bacharelado em Sistemas de Informação  
Informática Aplicada à Educação I · AP2 · 2026

</div>

## Créditos e licenças

A identidade visual e o protótipo são da equipe. A marca e os elementos do mascote são desenhados em CSS. A interface utiliza as fontes Fredoka e Nunito, disponibilizadas pelo Google Fonts sob a SIL Open Font License 1.1. As fontes são carregadas pela internet, com fontes alternativas disponíveis no navegador caso não haja conexão.

As dependências possuem suas próprias licenças, incluindo MIT (React, React Router e Vite) e BSD (Django). O repositório não apresenta um arquivo `LICENSE` próprio; as licenças das dependências não constituem automaticamente uma licença de distribuição do projeto.

---

<div align="center">

**TraceQuest** · Cada erro também é uma pista. 🔎

</div>

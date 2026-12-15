# VETTRO — Auditoria institucional da Fase 03

## 1. Identificação

- Produto: VETTRO.
- Slogan: Dirija. Controle. Evolua.
- Plataforma: Deja Platform.
- Fase: 03 — Integração institucional e segurança.
- Responsável: Dejair Lazzarotto.
- Data da auditoria: 15/12/2026.
- Branch: `feat/vettro`.
- Commit de referência: `f6df82c`.
- Status da auditoria: Concluída.
- Status do planejamento: Aprovado.
- Status da implementação: Não iniciada.

## 2. Objetivo

Registrar o levantamento da arquitetura institucional existente,
identificar componentes reutilizáveis e estabelecer o planejamento
técnico para integração do VETTRO à Deja Platform.

A Fase 03 deverá permitir que um assinante autenticado e autorizado
acesse exclusivamente seus próprios dados, respeitando as permissões
institucionais e a situação de sua licença comercial.

## 3. Documentos de referência

- `README.md`
- `functional-requirements.md`
- `business-rules.md`
- `technical-architecture.md`
- `development-roadmap.md`
- `access-and-commercial-governance.md`
- `payment-integration.md`

Referências institucionais:

- `docs/products/deja-indicadores/security/`
- `docs/products/deja-indicadores/billing-licensing/`
- `docs/products/deja-indicadores/tenant-management/`

Este documento complementa os requisitos homologados.
Alterações de requisitos dependem de aprovação expressa.

## 4. Metodologia da auditoria

A auditoria foi realizada mediante inspeção dos arquivos
versionados na branch `feat/vettro`, consulta direta ao GitHub
e levantamento complementar dos arquivos do repositório local.

Foram examinados:

- Estrutura do backend.
- Modelos de persistência.
- Migrações Alembic.
- Serviços institucionais.
- Repositórios SQLAlchemy.
- Autenticação e autorização.
- Gestão de organizações e tenants.
- Gestão de módulos.
- Serviços de verificação de identidade.
- Dependências entre aplicações.
- Gerenciamento de transações.
- Testes automatizados existentes.
- Documentação institucional de Billing e Licensing.

Limites da auditoria:

- Nenhuma alteração no banco de dados.
- Nenhuma alteração no ambiente de produção.
- Nenhuma execução de migrações.
- Nenhuma alteração no código de implementação.
- Nenhuma execução dos testes durante o levantamento.
- Nenhuma publicação no Contabo.

Os resultados representam a inspeção estática do código
e da documentação disponíveis na data da auditoria.

## 5. Resultados da auditoria

### 5.1. Arquitetura institucional

O backend existente utiliza FastAPI e SQLAlchemy.

Diretório principal:

`deja-platform-api/src/deja_platform_api/`

Componentes relevantes identificados:

- `authentication/`
- `user_management/`
- `tenant_management/`
- `module_management/`
- `core/`
- `api/`
- `fotos/authentication/`

O roteador institucional está registrado em:

`api/router.py`

A aplicação principal registra o roteador sob o prefixo `/api`.

O módulo de backend do VETTRO deverá respeitar
a organização arquitetural existente.

### 5.2. Autenticação institucional

Foram identificados os seguintes endpoints:

- `POST /api/v1/auth/login`
- `GET /api/v1/auth/me`

Recursos existentes:

- Verificação de credenciais.
- Hash de senhas.
- Emissão e validação de JWT.
- Expiração de tokens.
- Versionamento de credenciais.
- Validação do estado do usuário.
- Validação do escopo institucional.
- Identificação dos módulos habilitados.
- Identificação das permissões por módulo.
- Dependência `get_current_user`.

A autenticação institucional deverá ser reutilizada.

Não criar um sistema independente de credenciais para o VETTRO.

### 5.3. Estrutura organizacional

Foram identificadas as seguintes tabelas:

| Tabela | Responsabilidade |
|---|---|
| organizations | Organizações institucionais |
| tenants | Contextos individualizados |
| environments | Ambientes de execução |
| users | Usuários e credenciais |
| modules | Catálogo institucional de módulos |
| organization_modules | Habilitação de módulos |
| user_module_access | Permissões individuais por módulo |

O modelo inicial previsto para o VETTRO considera:

1. Deja Platform.
2. Organização VETTRO.
3. Tenant individual por assinante.
4. Ambiente institucional associado.
5. Usuário autorizado.

A estrutura definitiva deverá considerar a compatibilidade
com identidades institucionais preexistentes.

### 5.4. Resolução de identidade

O modelo atual de usuários possui vínculos individuais com:

- `organization_id`
- `tenant_id`
- `environment_id`

A restrição de unicidade identificada é:

`uq_users_organization_email`

Composição:

- `organization_id`
- `email`

O endereço de e-mail não constitui um identificador global
suficiente para resolução automática de identidade.

A autenticação atual utiliza o método:

`find_by_organization_and_email`

A ausência do código da organização direciona a consulta
ao escopo de usuários sem organização.

Não foi localizado um mecanismo institucional geral
de resolução automática de identidade entre organizações.

Essa característica deverá ser considerada antes
da implementação do autocadastro comercial.

### 5.5. Identidade e experiência do assinante

A interface homologada do VETTRO possui:

- E-mail.
- Senha.

O acesso cotidiano deverá preservar essa simplicidade.

O assinante não deverá precisar administrar conceitos
internos de organização, tenant ou ambiente.

O backend deverá resolver o contexto autorizado
de maneira segura e determinística.

Requisitos:

- Preservar identidades existentes.
- Evitar duplicação indevida de usuários.
- Não vincular contas exclusivamente pelo e-mail informado.
- Exigir comprovação de identidade.
- Preservar vínculos com outros produtos.
- Impedir associação automática ambígua.
- Tratar e-mails existentes em múltiplas organizações.
- Impedir exposição da existência de contas a terceiros.

A estratégia definitiva de vinculação deverá ser documentada
e validada antes da criação das estruturas de persistência.

### 5.6. Verificação de identidade e recuperação de senha

O módulo Fotos possui mecanismos existentes para:

- Geração de códigos temporários.
- Armazenamento de hash dos códigos.
- Controle de validade.
- Controle de tentativas.
- Consumo único.
- Controle de reenvio.
- Registro do estado de entrega.
- Limitação de requisições.
- Confirmação de credenciais.
- Invalidação de tokens por alteração de credenciais.

O serviço institucional de e-mail encontra-se em:

`core/email.py`

Foi identificada uma dependência da própria interface
institucional em relação aos endpoints do módulo Fotos:

- `/api/fotos/auth/password-reset/request`
- `/api/fotos/auth/password-reset/confirm`

A recuperação de senha admite regras institucionais
mais abrangentes que a ativação específica do Fotos.

A ativação de conta permanece vinculada a regras
de autorização daquele produto.

Diretriz:

Avaliar a extração dos mecanismos compartilháveis
para a camada institucional, preservando contratos,
comportamentos e endpoints existentes.

As regras específicas de cada produto deverão permanecer
separadas das responsabilidades institucionais comuns.

### 5.7. Autorização e isolamento

Foram identificados mecanismos institucionais para:

- Validação de papéis.
- Validação de módulos habilitados.
- Validação de permissões individuais.
- Validação de organização.
- Validação de tenant.
- Validação de ambiente.

O VETTRO deverá utilizar autorização no backend
para todas as operações protegidas.

Cada operação deverá considerar:

1. Identidade autenticada.
2. Estado da identidade.
3. Vínculo autorizado com o produto.
4. Contexto institucional válido.
5. Permissão da operação.
6. Propriedade dos registros.
7. Elegibilidade comercial, quando aplicável.

O contexto de propriedade deverá ser determinado
pelo servidor a partir dos vínculos autorizados.

Identificadores recebidos do frontend não constituem
comprovação de propriedade ou autorização.

A proteção das rotas Angular deverá complementar
as validações obrigatórias do backend.

Privilégios administrativos institucionais deverão
possuir tratamento explícito e auditável.

### 5.8. Billing e Licensing

Foi localizada documentação institucional em:

`docs/products/deja-indicadores/billing-licensing/`

A arquitetura documentada contempla:

- Planos.
- Assinaturas.
- Licenças.
- Consumo.
- Faturamento.
- Elegibilidade comercial.
- Integração com Tenant Management.
- Integração com Security.
- Rastreabilidade.

Durante o levantamento não foram identificados modelos,
migrações ou serviços completos de persistência comercial
correspondentes a essa documentação.

A implementação deverá respeitar a separação entre:

- Identidade institucional.
- Autorização de acesso.
- Contexto organizacional.
- Licenciamento comercial.
- Processamento financeiro.

O licenciamento deverá ser projetado para reutilização
por outros produtos da Deja Platform.

### 5.9. Regras comerciais vigentes

- Período experimental gratuito de 30 dias consecutivos.
- Período de tolerância de 5 dias consecutivos.
- Mensalidade de R$ 14,90.
- Suspensão comercial após o término da tolerância.
- Possibilidade de reativação da licença.
- Preservação da identidade institucional.
- Preservação dos dados conforme as políticas homologadas.
- Mercado Pago como primeiro provedor financeiro.
- PIX e QR Code conforme planejamento comercial.

A Fase 03 contemplará a fundação do licenciamento
e a autorização baseada na situação da licença.

A integração financeira completa deverá respeitar
as fases estabelecidas no roadmap oficial.

A suspensão comercial do VETTRO não deverá suspender
a identidade institucional ou outros produtos autorizados.

### 5.10. Provisionamento

O arquivo institucional `bootstrap.py` contempla
a criação do primeiro administrador da plataforma.

Não foi localizado um serviço completo de provisionamento
automático de assinantes comerciais.

Existem serviços administrativos para criação e gestão de:

- Organizações.
- Tenants.
- Ambientes.
- Usuários.
- Módulos.
- Permissões.

Esses componentes deverão ser avaliados para reutilização
respeitando seus requisitos de autorização e transação.

O autocadastro comercial não poderá conceder privilégios
administrativos institucionais ao assinante.

### 5.11. Gerenciamento transacional

O arquivo `core/database.py` disponibiliza:

- `SessionLocal`.
- `get_db_session`.
- Sessão SQLAlchemy por requisição.
- `autoflush=False`.
- `expire_on_commit=False`.

Foram identificados repositórios administrativos
que realizam commits internamente.

Também foram identificados mecanismos de persistência
com `flush()` e confirmação coordenada em módulos
como Chamados e Fotos.

Não foi localizada uma implementação institucional
explícita de Unit of Work.

O provisionamento deverá utilizar uma fronteira
transacional claramente definida.

Dentro da transação de provisionamento:

- Utilizar uma sessão compartilhada.
- Evitar commits intermediários.
- Utilizar flush quando necessário.
- Confirmar as gravações relacionadas conjuntamente.
- Executar rollback em caso de falha.

Operações externas, como envio de e-mail, deverão
possuir tratamento próprio de consistência e recuperação.

Controles de segurança que precisem persistir após
tentativas inválidas deverão preservar essa característica.

### 5.12. Integridade e concorrência

Foram localizados testes existentes relacionados a:

- Rollback.
- Idempotência.
- Concorrência em MySQL.
- Rejeição de registros duplicados.
- Emissão concorrente de códigos.
- Confirmação concorrente de códigos.
- Consumo único de credenciais temporárias.

As referências deverão orientar os testes do VETTRO.

O provisionamento comercial deverá garantir:

- Atomicidade.
- Idempotência.
- Integridade referencial.
- Controle de concorrência.
- Restrições de unicidade adequadas.
- Recuperação segura após falhas.
- Ausência de registros órfãos.
- Ausência de concessão duplicada do período experimental.

A repetição de uma solicitação válida já concluída
não poderá criar uma segunda assinatura indevida.

### 5.13. Frontend Angular

O projeto encontra-se em:

`workspace/projects/vettro/`

Rotas homologadas na Fase 02:

- `/`
- `/login`
- `/dashboard`

A rota Dashboard permanece temporariamente aberta
para homologação local da interface.

O login ainda não está integrado à autenticação real.

A Fase 03 deverá implementar a integração institucional,
o gerenciamento de sessão e a proteção das rotas.

O comportamento offline deverá respeitar a autorização,
a privacidade e a situação comercial do assinante.

O cache de recursos públicos da aplicação não deverá
ser utilizado como autorização para acessar dados privados.

## 6. Riscos identificados

| ID | Risco | Tratamento previsto |
|---|---|---|
| R01 | E-mail presente em várias organizações | Resolução segura de identidade |
| R02 | Duplicação de usuários | Vinculação autenticada |
| R03 | Alteração indevida de vínculos existentes | Preservação do contexto original |
| R04 | Cadastro parcialmente concluído | Transação coordenada |
| R05 | Cadastros simultâneos | Restrições e controle de concorrência |
| R06 | Acesso entre assinantes | Validação de escopo e propriedade |
| R07 | Suspensão de outros produtos | Licenciamento independente |
| R08 | Regressão no VIVARO | Compatibilidade e testes |
| R09 | Regressão na Deja Platform | Testes institucionais |
| R10 | Duplicação de período experimental | Controle persistente e idempotente |
| R11 | Exposição de dados em cache | Política de sessão e armazenamento |
| R12 | Dependência comercial específica | Serviços institucionais reutilizáveis |

## 7. Planejamento aprovado da Fase 03

A divisão em oito etapas foi aprovada em 15/12/2026.

As etapas representam a sequência de implementação
e complementam o roadmap oficial.

### 03.1 — Fundação institucional e cadastro do módulo

Atividades:

- [ ] Revisar o catálogo institucional de módulos.
- [ ] Definir a chave institucional do VETTRO.
- [ ] Definir a responsabilidade do módulo.
- [ ] Definir o contexto organizacional.
- [ ] Documentar o modelo inicial de isolamento.
- [ ] Registrar diretrizes de segurança e privacidade.
- [ ] Implementar o cadastro institucional do módulo.
- [ ] Validar a migração em desenvolvimento.
- [ ] Executar testes e regressões.
- [ ] Registrar commit da etapa.

Critério de aprovação:

Módulo VETTRO reconhecido pela infraestrutura institucional,
sem alteração indevida dos acessos existentes.

### 03.2 — Identidade e vinculação segura de usuários

Atividades:

- [ ] Definir a estratégia de resolução de identidade.
- [ ] Definir o vínculo institucional com produtos.
- [ ] Tratar identidades existentes.
- [ ] Tratar e-mails ambíguos.
- [ ] Preservar os vínculos organizacionais originais.
- [ ] Definir regras de autorização do assinante.
- [ ] Validar o modelo de persistência.
- [ ] Implementar os componentes necessários.
- [ ] Executar testes e regressões.
- [ ] Registrar commit da etapa.

Critério de aprovação:

Identidade institucional resolvida com segurança,
sem duplicação indevida ou alteração de outros produtos.

### 03.3 — Verificação institucional e recuperação de senha

Atividades:

- [ ] Revisar os mecanismos existentes do Fotos.
- [ ] Identificar componentes compartilháveis.
- [ ] Definir contratos institucionais reutilizáveis.
- [ ] Preservar os endpoints existentes.
- [ ] Implementar confirmação de e-mail.
- [ ] Implementar recuperação de senha.
- [ ] Validar expiração e consumo único.
- [ ] Validar limitação de tentativas e reenvios.
- [ ] Executar regressões do VIVARO e da plataforma.
- [ ] Registrar commit da etapa.

Critério de aprovação:

Verificação de identidade e recuperação de senha
funcionais, com compatibilidade comprovada.

### 03.4 — Licenciamento institucional

Atividades:

- [ ] Definir o modelo institucional de licenciamento.
- [ ] Definir estados e transições comerciais.
- [ ] Definir a elegibilidade de utilização.
- [ ] Implementar o período experimental.
- [ ] Implementar o período de tolerância.
- [ ] Implementar suspensão comercial.
- [ ] Preparar o mecanismo de reativação.
- [ ] Definir rastreabilidade das transições.
- [ ] Validar limites temporais.
- [ ] Executar testes e regressões.
- [ ] Registrar commit da etapa.

Critério de aprovação:

Elegibilidade comercial determinada de forma consistente,
independente da validade da identidade institucional.

### 03.5 — Provisionamento automático e transacional

Atividades:

- [ ] Implementar o fluxo de autocadastro comercial.
- [ ] Integrar a confirmação de identidade.
- [ ] Criar ou vincular o usuário institucional.
- [ ] Criar ou identificar o tenant individual.
- [ ] Configurar o ambiente institucional.
- [ ] Conceder o acesso autorizado ao VETTRO.
- [ ] Criar ou identificar a licença aplicável.
- [ ] Garantir atomicidade.
- [ ] Garantir idempotência.
- [ ] Validar concorrência.
- [ ] Testar recuperação após falhas.
- [ ] Executar testes e regressões.
- [ ] Registrar commit da etapa.

Critério de aprovação:

Cadastro completo, consistente e recuperável,
sem duplicações ou registros órfãos.

### 03.6 — Backend, autorização e isolamento

Atividades:

- [ ] Criar a estrutura inicial do backend VETTRO.
- [ ] Registrar os routers institucionais.
- [ ] Implementar dependências de autorização.
- [ ] Resolver o contexto institucional autorizado.
- [ ] Validar permissões do produto.
- [ ] Integrar a elegibilidade comercial.
- [ ] Aplicar as regras de propriedade dos registros.
- [ ] Validar isolamento entre assinantes.
- [ ] Documentar os contratos da API.
- [ ] Executar testes e regressões.
- [ ] Registrar commit da etapa.

Critério de aprovação:

Endpoints protegidos contra acesso indevido,
respeitando identidade, permissões e licenciamento.

### 03.7 — Integração Angular e gerenciamento de sessão

Atividades:

- [ ] Integrar o login institucional.
- [ ] Implementar a interface de autocadastro.
- [ ] Integrar confirmação de e-mail.
- [ ] Integrar recuperação de senha.
- [ ] Implementar gerenciamento de sessão.
- [ ] Implementar encerramento de sessão.
- [ ] Implementar proteção das rotas.
- [ ] Tratar credenciais expiradas ou invalidadas.
- [ ] Integrar estados comerciais autorizados.
- [ ] Revisar comportamento offline.
- [ ] Preservar a identidade visual homologada.
- [ ] Executar testes e build.
- [ ] Registrar commit da etapa.

Critério de aprovação:

Fluxo completo de acesso pelo frontend,
com sessão institucional real e rotas protegidas.

### 03.8 — Homologação e encerramento

Atividades:

- [ ] Executar testes unitários.
- [ ] Executar testes de integração.
- [ ] Executar testes de provisionamento.
- [ ] Executar testes de licenciamento.
- [ ] Executar testes de isolamento.
- [ ] Executar testes de concorrência.
- [ ] Executar testes de segurança.
- [ ] Executar regressões institucionais.
- [ ] Executar regressões do VIVARO.
- [ ] Validar o build de produção.
- [ ] Homologar os fluxos completos.
- [ ] Atualizar a documentação.
- [ ] Atualizar o roadmap oficial.
- [ ] Auditar o repositório.
- [ ] Registrar commits de encerramento.
- [ ] Publicar a branch no GitHub.
- [ ] Confirmar a sincronização.

Critério de aprovação:

Usuário autenticado e autorizado, sem acesso
aos registros de outros assinantes.

Compatibilidade preservada com as aplicações existentes.

## 8. Matriz mínima de testes da Fase 03

| ID | Cenário | Resultado esperado |
|---|---|---|
| T01 | Novo assinante válido | Cadastro concluído |
| T02 | Identidade existente comprovada | Vinculação segura |
| T03 | E-mail ambíguo | Associação automática impedida |
| T04 | Confirmação expirada | Solicitação rejeitada |
| T05 | Código já consumido | Reutilização rejeitada |
| T06 | Cadastro repetido | Sem duplicação |
| T07 | Cadastros concorrentes | Uma concessão válida |
| T08 | Falha intermediária | Gravações relacionadas revertidas |
| T09 | Token expirado | Acesso rejeitado |
| T10 | Credenciais alteradas | Token anterior invalidado |
| T11 | Usuário institucional inativo | Acesso rejeitado |
| T12 | Módulo desabilitado | Acesso operacional rejeitado |
| T13 | Assinante A acessando dados de B | Acesso rejeitado |
| T14 | Período experimental válido | Acesso permitido |
| T15 | Período de tolerância válido | Acesso conforme regras homologadas |
| T16 | Tolerância encerrada | Suspensão comercial aplicada |
| T17 | Licença reativada | Acesso restabelecido |
| T18 | VETTRO suspenso | Outros produtos preservados |
| T19 | Encerramento de sessão | Dados privados protegidos |
| T20 | Regressão do VIVARO | Fluxos existentes preservados |
| T21 | Regressão da plataforma | Fluxos existentes preservados |
| T22 | Repetição do período experimental | Concessão indevida impedida |
| T23 | Alteração de contexto pelo cliente | Escopo autorizado preservado |
| T24 | Falha no envio de confirmação | Recuperação controlada |

## 9. Decisões arquiteturais pendentes

As seguintes decisões deverão ser analisadas e validadas
nas respectivas etapas antes da implementação definitiva:

- Modelo de vinculação entre identidade e produtos.
- Estratégia de resolução de e-mails ambíguos.
- Identificador institucional da organização VETTRO.
- Estrutura definitiva dos tenants individuais.
- Escopo e papéis administrativos.
- Localização dos serviços compartilhados de verificação.
- Contratos institucionais de confirmação de identidade.
- Modelo de persistência comercial.
- Estados e transições de licença.
- Referência temporal dos períodos comerciais.
- Estratégia de gerenciamento de sessão.
- Política de armazenamento local e cache privado.
- Estratégia de recuperação de operações interrompidas.
- Estratégia de rastreabilidade e retenção dos eventos.

A aprovação deste planejamento não representa
aprovação automática dessas decisões pendentes.

## 10. Diretrizes de desenvolvimento

- Trabalhar na branch `feat/vettro`.
- Consultar os arquivos versionados antes de alterá-los.
- Preservar os requisitos homologados.
- Priorizar o reaproveitamento institucional.
- Evitar estruturas paralelas desnecessárias.
- Preservar a compatibilidade das aplicações existentes.
- Utilizar migrações versionadas para alterações estruturais.
- Validar alterações de persistência em desenvolvimento.
- Executar testes correspondentes a cada etapa.
- Executar regressões proporcionais ao impacto.
- Revisar os diffs antes dos commits.
- Organizar commits por responsabilidade.
- Documentar decisões arquiteturais relevantes.
- Não antecipar funcionalidades comerciais de fases posteriores.
- Não realizar merge na master sem autorização expressa.
- Não alterar o banco de produção sem autorização expressa.
- Não publicar no Contabo sem autorização expressa.

## 11. Registro de aprovação

Em 15/12/2026 foi aprovada a divisão da Fase 03
em oito etapas de desenvolvimento.

Também foi aprovada a criação deste documento
como registro permanente da auditoria institucional
e referência para continuidade do projeto.

O início da implementação deverá respeitar a sequência
de trabalho e as validações estabelecidas.

---

VETTRO — Dirija. Controle. Evolua.

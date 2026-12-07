# VETTRO — Arquitetura Técnica

## Status

Versão: 1.1
Data: 06/12/2026
Status: Arquitetura inicial

## 1. Objetivo

Estabelecer a arquitetura técnica do VETTRO,
respeitando os princípios institucionais da
Deja Platform e o escopo funcional aprovado.

## 2. Referência arquitetural

A arquitetura inicial foi definida considerando
a auditoria do repositório Deja-HomeLab,
realizada sobre o commit:

f634863c724bf1542e19f9c1c760f71b9918c96f

Documentos institucionais de referência:

- ADR-001 — Platform Architecture.
- ADR-002 — NGINX Edge Layer.
- ADR-003 — Application Publication Standard.
- ADR-005 — Platform as a Framework.
- ADR-006 — Commercial Platform Modularization.

## 3. Princípios arquiteturais

- Monólito modular.
- Separação de responsabilidades.
- Independência das regras de negócio.
- Reutilização dos componentes institucionais.
- Segurança por padrão.
- Isolamento multi-tenant.
- Operação offline.
- Sincronização idempotente.
- Baixo custo operacional.
- Evolução incremental.
- Testabilidade.
- Rastreabilidade.
- Compatibilidade com as aplicações existentes.

## 4. Arquitetura geral

VETTRO PWA
    |
    | HTTPS / JSON
    |
NGINX
    |
Deja Platform API
    |
Domínio VETTRO
    |
SQLAlchemy
    |
MySQL

O VETTRO utilizará a API central existente.

Não serão criados servidores, APIs independentes
ou bancos de dados adicionais sem justificativa
técnica documentada.

## 5. Frontend

### 5.1. Tecnologias

- Angular.
- TypeScript.
- SCSS.
- RxJS.
- Angular Signals.
- Angular Router.
- Angular Service Worker.
- IndexedDB.

As versões deverão respeitar a compatibilidade
com o workspace existente.

Não atualizar dependências compartilhadas sem
avaliar o impacto sobre as demais aplicações.

### 5.2. Localização

workspace/projects/vettro/

Estrutura preliminar:

    vettro/
    |-- public/
    |-- src/
    |   |-- app/
    |   |   |-- core/
    |   |   |-- shared/
    |   |   |-- layout/
    |   |   |-- features/
    |   |   |   |-- authentication/
    |   |   |   |-- dashboard/
    |   |   |   |-- journeys/
    |   |   |   |-- vehicles/
    |   |   |   |-- refueling/
    |   |   |   |-- maintenance/
    |   |   |   |-- expenses/
    |   |   |   |-- financial-planning/
    |   |   |   |-- imports/
    |   |   |   |-- analytics/
    |   |   |   |-- settings/
    |   |   |-- app.config.ts
    |   |   |-- app.routes.ts
    |   |-- environments/
    |   |-- styles.scss
    |   |-- main.ts
    |   |-- index.html
    |-- ngsw-config.json
    |-- tsconfig.app.json
    |-- tsconfig.spec.json

A estrutura definitiva deverá respeitar os padrões
da versão efetivamente instalada do Angular.

### 5.3. Identidade visual

O mockup aprovado em 06/12/2026 constitui
a referência visual inicial do produto.

Diretrizes:

- Verde como cor institucional.
- Branco como superfície principal.
- Grafite para textos e elementos de contraste.
- Vermelho para resultados negativos e alertas críticos.
- Amarelo para alertas preventivos.
- Tipografia legível.
- Interface limpa.
- Componentes com espaçamento consistente.
- Botões adequados à interação por toque.
- Navegação simplificada.
- Acessibilidade.
- Priorização de informações financeiras relevantes.

O produto deverá possuir identidade própria,
sem reproduzir a interface do Uber Driver.

Os componentes visuais deverão ser reutilizáveis
dentro do próprio VETTRO.

### 5.4. Navegação principal

- Início.
- Jornadas.
- Financeiro.
- Veículo.
- Mais.

As funcionalidades secundárias deverão permanecer
organizadas dentro dos respectivos módulos.

A disposição definitiva será homologada
durante a implementação das interfaces.

### 5.5. PWA

O aplicativo deverá possuir:

- Manifesto próprio.
- Ícones próprios.
- Nome e identidade visual independentes.
- Service Worker próprio.
- Instalação na tela inicial.
- Interface responsiva.
- Estratégia de atualização.
- Escopo restrito ao diretório do VETTRO.

O Service Worker do VETTRO não deverá interferir
no funcionamento do VIVARO ou de outras aplicações.

Não será necessário desenvolver inicialmente
um aplicativo Android nativo.

## 6. Backend

### 6.1. Tecnologias

- Python.
- FastAPI.
- Pydantic.
- SQLAlchemy.
- Alembic.
- MySQL.
- Pytest.

### 6.2. Localização

deja-platform-api/src/deja_platform_api/vettro/

Estrutura preliminar:

    vettro/
    |-- __init__.py
    |-- access/
    |-- vehicles/
    |-- journeys/
    |-- refueling/
    |-- maintenance/
    |-- expenses/
    |-- revenues/
    |-- financing/
    |-- financial_planning/
    |-- imports/
    |-- analytics/
    |-- synchronization/

Cada domínio deverá utilizar, quando aplicável:

- models.py
- schemas.py
- repository.py
- service.py
- dependencies.py
- router.py
- exceptions.py

Não criar arquivos vazios exclusivamente
para reproduzir a estrutura proposta.

Os componentes deverão surgir conforme
a necessidade de implementação.

### 6.3. Responsabilidades

Router:

- Exposição dos endpoints.
- Validação dos contratos.
- Recebimento do contexto autenticado.
- Delegação das operações aos serviços.

Service:

- Regras de negócio.
- Validação de propriedade.
- Coordenação das operações.
- Cálculos financeiros.
- Garantia de consistência.

Repository:

- Acesso ao banco de dados.
- Consultas com escopo obrigatório.
- Persistência.
- Suporte às operações transacionais.

Models:

- Representação persistente das entidades.
- Restrições.
- Relacionamentos.
- Índices.

Schemas:

- Contratos de entrada e saída.
- Validação de tipos.
- Serialização.
- Documentação dos dados.

## 7. API

Prefixo proposto:

/api/vettro/

Recursos iniciais:

- /api/vettro/vehicles
- /api/vettro/journeys
- /api/vettro/refuelings
- /api/vettro/maintenance
- /api/vettro/expenses
- /api/vettro/revenues
- /api/vettro/financing
- /api/vettro/financial-planning
- /api/vettro/imports
- /api/vettro/analytics
- /api/vettro/sync

Os contratos definitivos serão estabelecidos
durante a implementação de cada módulo.

Os routers serão registrados na API central
seguindo o padrão existente.

Não alterar contratos utilizados por outros produtos.

## 8. Integração institucional

Reutilizar os componentes existentes de:

- Autenticação.
- Gerenciamento de usuários.
- Organizações.
- Tenants.
- Ambientes.
- Catálogo de módulos.
- Permissões.
- Configuração.
- Banco de dados.
- Tratamento de exceções.

Chave comercial proposta:

vettro

A inclusão no catálogo deverá preservar
os módulos atualmente existentes.

## 9. Arquitetura multi-tenant

### 9.1. Modelo inicial

Modelo proposto:

Deja Platform
    |
Organização VETTRO
    |
Tenant individual do assinante
    |
Ambiente institucional
    |
Usuário autorizado

Cada assinante deverá possuir isolamento lógico
de seus dados profissionais e pessoais.

A decisão deverá ser validada durante
a implementação da autorização do produto.

### 9.2. Segurança dos dados

O contexto institucional deverá ser obtido
a partir da identidade autenticada.

Identificadores recebidos pelo frontend
não constituem autorização de acesso.

Os repositories do VETTRO deverão exigir
escopo de propriedade nas consultas.

Não permitir acesso a registros de outro assinante
por manipulação de identificadores.

A política de autorização do VETTRO deverá
impedir acesso administrativo indiscriminado
aos dados financeiros pessoais dos motoristas.

## 10. Autenticação

Utilizar a autenticação central existente:

POST /api/v1/auth/login
GET /api/v1/auth/me

Avaliar a reutilização dos mecanismos existentes
de ativação de contas e recuperação de senha.

Não duplicar serviços institucionais
sem necessidade comprovada.

A persistência da sessão deverá ser definida
considerando os riscos de segurança de aplicações web.

Não armazenar senhas em IndexedDB,
localStorage ou outras formas de persistência local.

A expiração da sessão não deverá provocar
perda de dados registrados offline.

A sincronização exigirá autenticação válida.

## 11. Banco de dados

Utilizar o banco MySQL existente.

As tabelas específicas deverão utilizar
o prefixo vettro_.

As entidades deverão possuir:

- Identificador único.
- Escopo institucional obrigatório.
- Data de criação.
- Data de atualização.
- Restrições de integridade.
- Índices compatíveis com as consultas.
- Controle de propriedade.

Valores monetários deverão utilizar DECIMAL.

Cálculos financeiros deverão utilizar Decimal
no backend.

Horários deverão ser armazenados em UTC.

Registros financeiros e históricos relevantes
deverão possuir mecanismos de rastreabilidade.

O modelo definitivo será documentado
em database-model.md.

## 12. Operação offline

### 12.1. Persistência local

Utilizar IndexedDB para operações essenciais:

- Início de jornada.
- Pausa e retomada.
- Encerramento de jornada.
- Registro de despesas.
- Registro de abastecimentos.
- Registro de ocorrências.
- Consulta aos dados locais disponíveis.

A primeira autenticação dependerá
de conexão com o servidor.

O armazenamento offline deverá ser limitado
aos dados necessários para a utilização do produto.

### 12.2. Limitações

O armazenamento local do navegador poderá
ser removido pelo usuário ou pelo sistema.

O aplicativo deverá identificar registros
ainda não sincronizados.

Não apresentar a persistência local
como substituta de backups.

### 12.3. Segurança local

Separar os registros locais por usuário
e contexto institucional.

Impedir que uma conta acesse os dados
offline de outra conta.

O encerramento da sessão deverá tratar
registros pendentes de sincronização
sem provocar perda silenciosa de informações.

## 13. Sincronização

A sincronização deverá utilizar
uma fila persistente de operações.

Cada operação deverá identificar:

- Identificador único.
- Contexto do proprietário.
- Tipo de operação.
- Entidade relacionada.
- Data da operação.
- Estado da sincronização.
- Quantidade de tentativas.
- Último erro, quando aplicável.

Estados preliminares:

- Pendente.
- Em processamento.
- Sincronizado.
- Conflito.
- Falha.

O servidor deverá reconhecer operações repetidas
sem duplicar registros.

As operações deverão respeitar suas dependências.

Conflitos não deverão ser resolvidos mediante
sobrescrita silenciosa de dados financeiros.

A sincronização deverá ocorrer quando o aplicativo
estiver ativo e houver conexão disponível.

Recursos de sincronização em segundo plano
poderão ser utilizados quando suportados,
sem constituir dependência obrigatória.

## 14. Importação de arquivos

A importação deverá ser independente
do formato específico de cada plataforma.

Fluxo proposto:

1. Receber arquivo.
2. Validar formato e tamanho.
3. Identificar origem.
4. Interpretar conteúdo.
5. Normalizar registros.
6. Apresentar prévia.
7. Identificar duplicidades.
8. Confirmar importação.
9. Conciliar receitas.
10. Recalcular indicadores.

Os formatos efetivamente suportados
dependerão da análise de arquivos reais.

Não utilizar credenciais da Uber.

Não acessar endpoints privados.

Não utilizar mecanismos de captura de tela,
notificações ou automação do Uber Driver.

Dados de passageiros não necessários aos
diagnósticos deverão ser descartados.

## 15. Inteligência operacional

Os diagnósticos utilizarão inicialmente:

- Regras de negócio.
- Estatística descritiva.
- Médias ponderadas.
- Comparações históricas.
- Análise de tendências.
- Indicadores financeiros.
- Critérios de confiança dos dados.

Os cálculos deverão ser determinísticos
e reproduzíveis.

O backend será a referência definitiva
para os resultados sincronizados.

Resultados calculados offline deverão
ser identificados como preliminares
quando dependerem de validação do servidor.

Não contratar serviços pagos de inteligência
artificial para a implementação inicial.

## 16. Segurança

- Comunicação exclusivamente por HTTPS em produção.
- Validação de autenticação e autorização.
- Isolamento entre assinantes.
- Validação dos arquivos importados.
- Limites de tamanho para requisições.
- Proteção contra abuso dos endpoints.
- Consultas parametrizadas.
- Tratamento seguro de exceções.
- Proteção das credenciais.
- Minimização de dados pessoais.
- Controle de acesso administrativo.
- Logs sem exposição de informações sensíveis.

Requisitos específicos de privacidade deverão
ser consolidados em security-and-privacy.md.

## 17. Testes

### 17.1. Backend

- Testes unitários.
- Testes de integração.
- Testes de endpoints.
- Testes de autorização.
- Testes de isolamento.
- Testes de migrações.
- Testes de cálculos financeiros.
- Testes de importação.
- Testes de idempotência.
- Testes de concorrência quando aplicável.

### 17.2. Frontend

- Testes de componentes.
- Testes de serviços.
- Testes de formulários.
- Testes de navegação.
- Testes de autenticação.
- Testes de persistência local.
- Testes de sincronização.
- Testes de tratamento de erros.

### 17.3. Homologação

- Android.
- iPhone.
- Computador.
- Conexão instável.
- Ausência de conexão.
- Atualização do PWA.
- Sessão expirada.
- Registros pendentes.
- Jornadas reais de trabalho.

Executar também os testes de regressão
dos componentes compartilhados afetados.

## 18. Ambientes

### Desenvolvimento

Windows
PowerShell
VS Code

Repositório local:

D:\ADD\Deja-HomeLab

Branch:

feat/vettro

### Produção

Ubuntu Server
Contabo
NGINX
Deja Platform API
MySQL

Endereço público:

https://app.deja.com.br/vettro/

API:

https://app.deja.com.br/api/vettro/

Diretório de publicação proposto:

/var/www/deja/apps/vettro/

Diretório persistente, se necessário:

/var/www/deja/storage/vettro/

## 19. Publicação

A publicação deverá seguir
os procedimentos existentes da Deja Platform.

Requisitos:

- Código versionado.
- Testes aprovados.
- Build aprovado.
- Homologação local.
- Backup prévio.
- Validação das migrações.
- Estratégia de rollback.
- Validação dos endpoints.
- Verificação das demais aplicações.
- Aprovação explícita do responsável.

Não publicar automaticamente em produção
durante o desenvolvimento.

## 20. Comercialização

O produto deverá nascer preparado
para futura oferta por assinatura.

A integração financeira automatizada constitui
requisito obrigatório para o lançamento comercial.

A primeira modalidade de pagamento será PIX dinâmico,
utilizando o Mercado Pago como provedor financeiro.

A geração de cobranças, confirmação de pagamentos,
renovação, suspensão e reativação das licenças
deverão ocorrer automaticamente.

O PIX Automático recorrente permanece como
possibilidade de evolução futura.

Os componentes institucionais de Billing e Licensing
deverão ser auditados e reutilizados sempre que
tecnicamente adequados.

A homologação inicial será realizada
pelo responsável pelo produto.

## 21. Decisões pendentes

- Contratos reais de importação da Uber.
- Modelo definitivo de dados.
- Política definitiva de sessões.
- Estratégia de resolução de conflitos offline.
- Política de retenção de arquivos importados.
- Critérios estatísticos de confiança.
- Modelo definitivo de assinaturas.
- Dimensionamento comercial da infraestrutura.

Essas decisões serão refinadas
durante as respectivas etapas de desenvolvimento.

## 22. Restrições

- Não duplicar funcionalidades da Uber.
- Não implementar GPS contínuo obrigatório.
- Não desenvolver aplicativos nativos inicialmente.
- Não criar microsserviços sem justificativa.
- Não alterar o Kernel desnecessariamente.
- Não comprometer o funcionamento do VIVARO.
- Não contratar serviços sem autorização.
- Não realizar integrações bancárias.
- Não utilizar serviços pagos de IA inicialmente.

## 23. Evolução arquitetural

A arquitetura deverá evoluir conforme
necessidades comprovadas do produto.

Toda mudança relevante deverá ser documentada,
testada e homologada.

A simplicidade deverá prevalecer
sobre a complexidade tecnológica desnecessária.

VETTRO — Dirija. Controle. Evolua.


## 24. Governança comercial e financeira

### 24.1. Responsabilidades institucionais

A Deja Platform deverá centralizar:

- Identidades.
- Autenticação.
- Autorização.
- Organizações.
- Tenants.
- Ambientes.
- Catálogo de produtos.
- Permissões.
- Licenciamento.
- Assinaturas.
- Cobranças.
- Pagamentos.
- Conciliação financeira.
- Configurações comerciais.
- Monitoramento.
- Auditoria.

O VETTRO deverá consumir esses recursos por meio
dos contratos institucionais autorizados.

### 24.2. Autocadastro e provisionamento

O usuário deverá criar sua conta diretamente
no VETTRO.

Após confirmação segura da identidade e autorização
do cadastro, a Deja Platform deverá realizar
o provisionamento automatizado do contexto individual.

O provisionamento deverá contemplar:

- Criação ou vinculação da identidade institucional.
- Criação ou identificação do tenant.
- Configuração do ambiente.
- Concessão das permissões iniciais.
- Vinculação ao produto VETTRO.
- Criação da licença.
- Ativação do período experimental.
- Registro de auditoria.

As operações deverão ser idempotentes.

Não criar identidades, tenants ou licenças
duplicadas em decorrência de novas tentativas.

### 24.3. Separação de responsabilidades

O sistema deverá distinguir:

- Identidade institucional.
- Autenticação.
- Autorização.
- Propriedade dos dados.
- Licença comercial.
- Assinatura.
- Cobrança.
- Pagamento.

O vencimento comercial do VETTRO não deverá
desabilitar globalmente a identidade institucional.

Cada produto deverá possuir controle independente
de autorização e licenciamento.

### 24.4. Parâmetros comerciais

Configuração inicial homologada:

- Mensalidade: R$ 14,90.
- Período experimental: 30 dias.
- Período de tolerância: 5 dias.
- Provedor financeiro: Mercado Pago.
- Modalidade inicial: PIX dinâmico.
- Geração de cobrança: automática.
- Confirmação financeira: automática.
- Renovação: automática.
- Suspensão: automática.
- Reativação: automática.

Os parâmetros deverão ser administrados
pela Deja Platform.

Não fixar parâmetros comerciais no frontend.

### 24.5. Arquitetura da integração financeira

VETTRO PWA
    |
Deja Platform API
    |
Billing and Licensing
    |
Payment Provider Interface
    |
Mercado Pago Provider
    |
Mercado Pago API

A integração com o provedor financeiro deverá
ocorrer exclusivamente no backend institucional.

O frontend não deverá possuir credenciais
de acesso ao Mercado Pago.

A implementação deverá permitir reutilização
por outros produtos comerciais da Deja Platform.

### 24.6. Processamento financeiro

A integração deverá contemplar:

- Geração automática de cobranças.
- Identificação individual dos pagamentos.
- PIX Copia e Cola.
- Recebimento de webhooks.
- Validação de autenticidade das notificações.
- Consulta oficial dos pagamentos.
- Processamento idempotente.
- Conciliação periódica.
- Tratamento de falhas temporárias.
- Renovação das licenças.
- Reativação das licenças.
- Auditoria financeira.
- Confirmação administrativa de contingência.

O recebimento de um webhook não deverá constituir,
isoladamente, confirmação definitiva de pagamento.

A liberação da licença dependerá da validação
financeira realizada pelo backend.

### 24.7. Agendamento e processamento periódico

Os componentes institucionais deverão possuir
mecanismos confiáveis para:

- Identificar períodos experimentais encerrados.
- Identificar assinaturas vencidas.
- Gerar cobranças.
- Identificar períodos de tolerância encerrados.
- Suspender licenças vencidas.
- Conciliar pagamentos pendentes.
- Reprocessar falhas temporárias.

A estratégia de execução periódica deverá ser
definida após auditoria da infraestrutura existente.

Não criar serviços adicionais sem necessidade
tecnicamente comprovada.

As operações deverão permanecer consistentes
em situações de concorrência e reinicialização.

### 24.8. Autorização comercial

O backend deverá determinar a situação
comercial da licença.

O frontend deverá consumir essa situação
para apresentar:

- Período experimental.
- Período de tolerância.
- Contagem regressiva.
- Valor devido.
- Prazo de regularização.
- Código PIX.
- Situação do pagamento.
- Situação da assinatura.

A manipulação do frontend não deverá permitir
a execução de operações não autorizadas.

A suspensão comercial deverá preservar
o acesso restrito aos próprios dados
e aos mecanismos de regularização.

### 24.9. Governança administrativa

A interface administrativa da Deja Platform
deverá disponibilizar recursos para:

- Gerenciamento de assinantes.
- Gerenciamento de licenças.
- Gerenciamento de assinaturas.
- Gerenciamento de cobranças.
- Gerenciamento de pagamentos.
- Configuração comercial.
- Monitoramento de acessos.
- Indicadores financeiros.
- Conciliação.
- Auditoria.
- Tratamento de contingências.

A implementação deverá respeitar o princípio
do menor privilégio.

Administradores comerciais não deverão possuir
acesso indiscriminado aos dados financeiros
pessoais dos motoristas.

### 24.10. Segurança financeira

- Utilizar HTTPS.
- Proteger credenciais do provedor.
- Separar ambientes de teste e produção.
- Validar notificações financeiras.
- Validar valores e referências de pagamento.
- Prevenir processamento duplicado.
- Proteger endpoints administrativos.
- Preservar a integridade das licenças.
- Registrar operações relevantes.
- Não versionar credenciais.
- Não expor tokens financeiros no frontend.

### 24.11. Operação offline

O licenciamento deverá considerar
a operação offline do VETTRO.

A expiração da sessão ou da licença
não deverá provocar perda de informações.

A autorização offline deverá possuir
validade limitada e revalidação pelo servidor.

A revogação imediata em dispositivos desconectados
não poderá ser garantida.

A política definitiva deverá estabelecer limites
de utilização offline compatíveis com a segurança
e a continuidade operacional.

### 24.12. Documentos normativos complementares

As especificações detalhadas encontram-se em:

- access-and-commercial-governance.md
- payment-integration.md

Esses documentos deverão ser considerados
referências obrigatórias durante a implementação.

A integração financeira automatizada deverá
estar homologada antes do lançamento comercial.

## 25. Histórico de revisão

### Versão 1.1

Data: 07/12/2026.

Alterações:

- Incorporação da governança comercial.
- Autocadastro institucional.
- Provisionamento automatizado.
- Licenciamento independente por produto.
- Mercado Pago como provedor financeiro inicial.
- Automação das cobranças PIX.
- Confirmação automática de pagamentos.
- Conciliação financeira.
- Renovação, suspensão e reativação automatizadas.
- Governança administrativa centralizada.
- Segurança financeira.
- Preservação da operação offline.

Decisões homologadas pelo responsável pelo produto.

VETTRO — Dirija. Controle. Evolua.

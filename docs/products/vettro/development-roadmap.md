# VETTRO — Roteiro de Desenvolvimento

## Informações gerais

Início: 06/12/2026
Branch: feat/vettro
Status: Em desenvolvimento

## Fase 01 — Fundação do produto

- [x] Definição da visão do produto.
- [x] Revisão do escopo.
- [x] Aprovação dos mockups.
- [x] Auditoria da arquitetura existente.
- [x] Criação da branch.
- [x] Documentação institucional.
- [x] Requisitos funcionais.
- [x] Regras de negócio.
- [x] Arquitetura técnica.
- [ ] Roteiro de desenvolvimento validado.
- [ ] Revisão consolidada da documentação.
- [ ] Commit.
- [ ] Publicação da branch no GitHub.

## Fase 02 — Identidade visual e estrutura PWA

- [ ] Criação do projeto Angular VETTRO.
- [ ] Configuração do workspace.
- [ ] Logotipo.
- [ ] Paleta de cores.
- [ ] Tipografia.
- [ ] Ícones.
- [ ] Manifesto PWA.
- [ ] Service Worker.
- [ ] Componentes visuais compartilhados.
- [ ] Tela de apresentação.
- [ ] Tela de login.
- [ ] Estrutura de navegação.
- [ ] Dashboard inicial.
- [ ] Testes.
- [ ] Build.
- [ ] Homologação visual.
- [ ] Commit.

Critério de aprovação:

Aplicação executável localmente, com identidade
visual compatível com os mockups aprovados.

## Fase 03 — Integração institucional e segurança

- [ ] Auditoria dos componentes institucionais existentes.
- [ ] Cadastro do módulo VETTRO.
- [ ] Definição do contexto institucional.
- [ ] Modelo de isolamento entre assinantes.
- [ ] Documentação de segurança e privacidade.
- [ ] Integração com autenticação central.
- [ ] Autocadastro de usuários.
- [ ] Confirmação de e-mail.
- [ ] Recuperação de senha.
- [ ] Provisionamento institucional automatizado.
- [ ] Vinculação de identidades existentes.
- [ ] Controle de acesso.
- [ ] Gerenciamento de sessão.
- [ ] Modelo institucional de licenciamento.
- [ ] Controle do período experimental.
- [ ] Controle do período de tolerância.
- [ ] Autorização baseada na situação da licença.
- [ ] Estrutura inicial do backend.
- [ ] Registro dos routers.
- [ ] Testes de autenticação.
- [ ] Testes de provisionamento.
- [ ] Testes de licenciamento.
- [ ] Testes de isolamento.
- [ ] Testes de regressão.
- [ ] Build.
- [ ] Commit.

Critério de aprovação:

Usuário autenticado e autorizado, sem acesso
aos registros de outros assinantes.

## Fase 04 — Veículos

- [ ] Modelo de dados.
- [ ] Migração Alembic.
- [ ] Cadastro de veículos.
- [ ] Edição de veículos.
- [ ] Seleção do veículo principal.
- [ ] Controle do hodômetro.
- [ ] Histórico de quilometragem.
- [ ] Dados patrimoniais.
- [ ] Interfaces.
- [ ] Testes.
- [ ] Build.
- [ ] Commit.

Critério de aprovação:

Cadastro completo do veículo e controle
consistente de sua quilometragem.

## Fase 05 — Jornadas e operação offline

- [ ] Modelo de dados.
- [ ] Migração Alembic.
- [ ] Estrutura IndexedDB.
- [ ] Fila persistente de sincronização.
- [ ] Controle de idempotência.
- [ ] Início de jornada.
- [ ] Jornada ativa.
- [ ] Pausa e retomada.
- [ ] Registro de ocorrências.
- [ ] Encerramento de jornada.
- [ ] Histórico.
- [ ] Correções rastreáveis.
- [ ] Sincronização com o backend.
- [ ] Tratamento de conflitos.
- [ ] Testes offline.
- [ ] Testes de concorrência.
- [ ] Testes de integração.
- [ ] Build.
- [ ] Commit.

Critério de aprovação:

Realizar uma jornada completa sem internet
e sincronizar posteriormente sem perda
ou duplicação de registros.

## Fase 06 — Abastecimentos

- [ ] Modelo de dados.
- [ ] Migração Alembic.
- [ ] Registro de abastecimentos.
- [ ] Tanque completo ou parcial.
- [ ] Histórico.
- [ ] Consumo médio.
- [ ] Custo por quilômetro.
- [ ] Estimativa de combustível consumido.
- [ ] Integração com jornadas.
- [ ] Operação offline.
- [ ] Testes.
- [ ] Build.
- [ ] Commit.

Critério de aprovação:

Calcular corretamente o consumo e distinguir
combustível adquirido de combustível consumido.

## Fase 07 — Despesas

- [ ] Modelo de dados.
- [ ] Migração Alembic.
- [ ] Categorias de despesas.
- [ ] Registro simplificado.
- [ ] Despesas fixas e variáveis.
- [ ] Despesas recorrentes.
- [ ] Vinculação com veículos.
- [ ] Vinculação com jornadas.
- [ ] Histórico.
- [ ] Operação offline.
- [ ] Testes.
- [ ] Build.
- [ ] Commit.

Critério de aprovação:

Registrar e consultar despesas sem duplicidades
e sem exigir interação durante a condução.

## Fase 08 — Manutenção

- [ ] Modelo de dados.
- [ ] Migração Alembic.
- [ ] Plano de manutenção.
- [ ] Registro de serviços.
- [ ] Histórico de manutenção.
- [ ] Controle por quilometragem.
- [ ] Controle por data.
- [ ] Controle de inspeções.
- [ ] Alertas preventivos.
- [ ] Provisões financeiras.
- [ ] Integração com despesas.
- [ ] Testes.
- [ ] Build.
- [ ] Commit.

Critério de aprovação:

Identificar corretamente os próximos serviços
e os custos estimados de manutenção.

## Fase 09 — Importação de dados da Uber

- [ ] Obtenção de arquivos oficiais reais.
- [ ] Análise dos formatos.
- [ ] Documentação dos contratos.
- [ ] Modelo de dados.
- [ ] Migração Alembic.
- [ ] Validação dos arquivos.
- [ ] Normalização.
- [ ] Prévia da importação.
- [ ] Identificação de duplicidades.
- [ ] Conciliação de receitas.
- [ ] Confirmação da importação.
- [ ] Rastreabilidade.
- [ ] Testes.
- [ ] Build.
- [ ] Commit.

Critério de aprovação:

Importar e conciliar dados reais da Uber
sem duplicar receitas ou movimentações.

Dependência:

Disponibilidade dos arquivos oficiais exportados
pela conta do motorista.

## Fase 10 — Diagnóstico da jornada

- [ ] Motor de cálculos financeiros.
- [ ] Receita profissional.
- [ ] Fluxo de caixa.
- [ ] Custos operacionais.
- [ ] Provisões de manutenção.
- [ ] Depreciação.
- [ ] Apropriação de custos fixos.
- [ ] Resultado operacional.
- [ ] Resultado econômico.
- [ ] Indicadores por quilômetro.
- [ ] Indicadores por hora.
- [ ] Identificação de dados incompletos.
- [ ] Diagnóstico mediante uma única ação.
- [ ] Testes matemáticos.
- [ ] Homologação dos resultados.
- [ ] Build.
- [ ] Commit.

Critério de aprovação:

Apresentar um diagnóstico compreensível,
rastreável e financeiramente consistente.

## Fase 11 — Inteligência operacional

- [ ] Histórico consolidado.
- [ ] Comparação entre jornadas.
- [ ] Indicadores semanais.
- [ ] Indicadores mensais.
- [ ] Análise de dias da semana.
- [ ] Análise de faixas horárias.
- [ ] Mapa de produtividade.
- [ ] Mapa de rentabilidade.
- [ ] Critérios de confiança estatística.
- [ ] Recomendações fundamentadas.
- [ ] Testes.
- [ ] Build.
- [ ] Commit.

Critério de aprovação:

Identificar oportunidades de melhoria
com base nos dados reais do motorista.

## Fase 12 — Planejamento financeiro

- [ ] Compromissos pessoais.
- [ ] Compromissos profissionais.
- [ ] Financiamentos.
- [ ] Controle de parcelas.
- [ ] Receitas complementares.
- [ ] Reservas financeiras.
- [ ] Metas mensais.
- [ ] Metas semanais.
- [ ] Metas diárias.
- [ ] Estimativa de horas necessárias.
- [ ] Simulação de cenários.
- [ ] Integração com o Dashboard.
- [ ] Testes.
- [ ] Build.
- [ ] Commit.

Critério de aprovação:

Calcular quanto o motorista precisa faturar
para cumprir seus compromissos financeiros
e preservar seu patrimônio.

## Fase 13 — Homologação e produção

- [ ] Revisão geral do código.
- [ ] Testes de regressão.
- [ ] Testes de segurança.
- [ ] Testes de isolamento.
- [ ] Testes de sincronização.
- [ ] Build de produção.
- [ ] Documentação de publicação.
- [ ] Documentação de rollback.
- [ ] Backup.
- [ ] Aprovação explícita para publicação.
- [ ] Publicação controlada.
- [ ] Validação do ambiente Contabo.
- [ ] Validação das demais aplicações.
- [ ] Instalação no celular.
- [ ] Homologação com jornadas reais.
- [ ] Validação com o Fiat Argo 2022.
- [ ] Correções identificadas na utilização.
- [ ] Aprovação operacional.

Critério de aprovação:

VETTRO estável, funcional e validado
em condições reais de trabalho.

## Fase 14 — Comercialização

- [ ] Revisão da experiência do usuário.
- [ ] Cadastro de assinantes.
- [ ] Ativação de contas.
- [ ] Recuperação de senha.
- [ ] Gestão de assinaturas.
- [ ] Definição do período experimental.
- [ ] Definição do preço comercial.
- [ ] Cobrança recorrente.
- [ ] Termos de uso.
- [ ] Política de privacidade.
- [ ] Exportação de dados pessoais.
- [ ] Exclusão de contas.
- [ ] Estrutura de suporte.
- [ ] Página comercial.
- [ ] Testes de segurança comercial.
- [ ] Homologação comercial.

Critério de aprovação:

Produto preparado para disponibilização
comercial a terceiros.

## Metodologia de desenvolvimento

- Executar um comando por vez.
- Utilizar PowerShell no ambiente Windows.
- Informar caminhos absolutos.
- Aguardar a confirmação de cada operação.
- Interromper o procedimento em caso de erro.
- Não solicitar verificações redundantes.
- Fornecer arquivos completos quando substituídos.
- Executar testes e builds por etapa.
- Realizar commits após validação.
- Preservar os produtos existentes.
- Não publicar em produção sem aprovação.

## Controle de escopo

Novas funcionalidades deverão ser avaliadas
quanto à necessidade, complexidade, custo
e impacto sobre o produto.

O roteiro poderá evoluir mediante aprovação
do responsável pelo VETTRO.

As fases representam uma sequência de referência,
não constituindo prazos contratuais.

A documentação do modelo de dados deverá evoluir
juntamente com a implementação das entidades.

VETTRO — Dirija. Controle. Evolua.


## Etapa complementar obrigatória — Governança comercial

Esta etapa deverá ser concluída antes do lançamento
comercial do VETTRO.

Sua execução deverá ser coordenada com as fases
operacionais e com os componentes institucionais
de Billing e Licensing.

### Governança administrativa

- [ ] Auditoria institucional de Billing e Licensing.
- [ ] Módulo administrativo comercial do VETTRO.
- [ ] Gerenciamento de assinantes.
- [ ] Gerenciamento de licenças.
- [ ] Gerenciamento de assinaturas.
- [ ] Gerenciamento de cobranças.
- [ ] Gerenciamento de pagamentos.
- [ ] Configuração de parâmetros comerciais.
- [ ] Gerenciamento de cortesias.
- [ ] Prorrogação de períodos experimentais.
- [ ] Monitoramento de acessos.
- [ ] Auditoria administrativa.
- [ ] Dashboard comercial.

### Integração financeira

- [ ] Validação da conta comercial Mercado Pago.
- [ ] Validação das tarifas efetivas.
- [ ] Definição dos contratos institucionais.
- [ ] Implementação do adaptador Mercado Pago.
- [ ] Configuração do ambiente de homologação.
- [ ] Geração automática de cobranças PIX.
- [ ] Identificação individual das cobranças.
- [ ] Prevenção de cobranças duplicadas.
- [ ] Implementação de webhooks.
- [ ] Validação de autenticidade dos webhooks.
- [ ] Confirmação automática de pagamentos.
- [ ] Conciliação financeira automática.
- [ ] Confirmação manual de contingência.
- [ ] Tratamento de devoluções.
- [ ] Tratamento de falhas financeiras.
- [ ] Renovação automática das licenças.
- [ ] Suspensão automática das licenças.
- [ ] Reativação automática após pagamento.
- [ ] Auditoria financeira.

### Experiência comercial do motorista

- [ ] Período experimental de 30 dias.
- [ ] Mensalidade inicial de R$ 14,90.
- [ ] Período de tolerância de 5 dias.
- [ ] Aviso após autenticação.
- [ ] Aviso na reabertura do PWA.
- [ ] Contagem regressiva.
- [ ] Barra indicadora do prazo restante.
- [ ] Código PIX Copia e Cola.
- [ ] Botão Copiar código PIX.
- [ ] Botão Continuar utilizando mesmo assim.
- [ ] Tela de assinatura suspensa.
- [ ] Solicitação de verificação de pagamento.
- [ ] Consulta da situação da assinatura.
- [ ] Consulta e exportação após suspensão.
- [ ] Preservação de jornadas em andamento.
- [ ] Preservação de registros offline.

### Homologação comercial

- [ ] Testes de autocadastro.
- [ ] Testes de ativação.
- [ ] Testes de licenciamento.
- [ ] Testes de vencimento.
- [ ] Testes de contagem regressiva.
- [ ] Testes de pagamentos PIX.
- [ ] Testes de webhooks.
- [ ] Testes de idempotência.
- [ ] Testes de conciliação.
- [ ] Testes de renovação.
- [ ] Testes de suspensão.
- [ ] Testes de reativação.
- [ ] Testes de segurança.
- [ ] Testes de isolamento.
- [ ] Testes de regressão institucional.
- [ ] Homologação visual.
- [ ] Homologação financeira.
- [ ] Validação dos termos de utilização.
- [ ] Validação da política de privacidade.
- [ ] Build.
- [ ] Commit.
- [ ] Aprovação para lançamento comercial.

### Critério de aprovação comercial

O VETTRO deverá estar apto a receber novos
assinantes, ativar contas, gerar cobranças,
confirmar pagamentos, renovar licenças,
suspender e reativar assinaturas automaticamente.

A operação comercial normal não deverá depender
de intervenção administrativa manual.

A confirmação administrativa deverá permanecer
disponível como mecanismo de contingência.

O PIX Automático recorrente não constitui
requisito obrigatório do lançamento inicial.

### Documentos normativos

- access-and-commercial-governance.md
- payment-integration.md
- security-and-privacy.md

Decisões comerciais homologadas em 07/12/2026.

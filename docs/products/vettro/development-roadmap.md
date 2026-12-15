# VETTRO — Roteiro de Desenvolvimento

## Informações gerais

Início: 06/12/2026
Branch: feat/vettro
Status: Em desenvolvimento

## Fase 01 — Fundação do produto

Status: Concluída em 07/12/2026.

- [x] Definição da visão do produto.
- [x] Revisão do escopo.
- [x] Aprovação dos mockups.
- [x] Auditoria da arquitetura existente.
- [x] Criação da branch.
- [x] Documentação institucional.
- [x] Requisitos funcionais.
- [x] Regras de negócio.
- [x] Arquitetura técnica.
- [x] Roteiro de desenvolvimento validado.
- [x] Revisão consolidada da documentação.
- [x] Commit.
- [x] Publicação da branch no GitHub.

## Fase 02 — Identidade visual e estrutura PWA

Status: Concluída.
Data da homologação: 08/12/2026.

- [x] Criação do projeto Angular VETTRO.
- [x] Configuração do workspace.
- [x] Logotipo.
- [x] Paleta de cores.
- [x] Tipografia.
- [x] Ícones.
- [x] Manifesto PWA.
- [x] Service Worker.
- [x] Componentes visuais e estilos globais.
- [x] Tela de apresentação.
- [x] Tela de login.
- [x] Adequação responsiva do Login.
- [x] Estrutura inicial de roteamento.
- [x] Estrutura de navegação inferior.
- [x] Dashboard inicial.
- [x] Configuração regional pt-BR.
- [x] Testes automatizados.
- [x] Testes de regressão.
- [x] Build de produção local.
- [x] Homologação visual.
- [x] Validação do caminho base /vettro/.
- [x] Validação do manifesto de cache.
- [x] Validação da integridade dos recursos.
- [x] Validação do registro do Service Worker.
- [x] Homologação offline da interface.
- [x] Instalação local do PWA no Windows.
- [x] Auditoria final do repositório.
- [x] Commit.
- [x] Publicação da branch no GitHub.

### Resultados da homologação

Testes automatizados:

- App: 2 de 2.
- Welcome: 9 de 9.
- Login: 11 de 11.
- Dashboard: 24 de 24.
- Total: 46 de 46.
- Taxa de aprovação: 100%.

Build de produção:

- Erros: 0.
- Advertências: 0.
- Bundle inicial: 251,43 kB.
- Transferência inicial estimada: 68,93 kB.
- Carregamento sob demanda dos componentes.
- Caminho base: /vettro/.

Limites de tamanho dos bundles:

- Bundle inicial: advertência 500 kB; erro 1 MB.
- Estilos por componente: advertência 10 kB; erro 16 kB.

Validação PWA:

- Service Worker instalado e ativado.
- Escopo restrito ao caminho /vettro/.
- Integridade dos 21 recursos de cache validada.
- Welcome, Login e Dashboard disponíveis offline.
- Instalação homologada no Windows.

### Decisões arquiteturais

- Preservar a navegação inferior no Dashboard.
- Adiar a extração da navegação para um componente compartilhado.
- Realizar essa refatoração quando houver necessidade concreta de reutilização.
- Manter os dados do Dashboard exclusivamente demonstrativos.
- Não implementar autenticação fictícia.
- Manter temporariamente o acesso direto ao Dashboard para homologação local.
- Implementar autenticação e proteção das rotas na Fase 03.
- Não publicar a aplicação em produção nesta fase.

### Funcionalidades adiadas

- Fotografia real do veículo, prevista na Fase 04.
- Navegação compartilhada entre módulos.
- Persistência e sincronização dos dados profissionais offline.
- Homologação em dispositivos Android e iPhone.
- Capturas de tela no manifesto para aprimorar a experiência de instalação.

Critério de aprovação:

Aplicação executável localmente, com identidade
visual compatível com os mockups aprovados.

Critério técnico e visual atendido em 08/12/2026.

### Encerramento formal

- Data de conclusão: 08/12/2026.
- Commit de implementação: `71ef5d6`.
- Branch: `feat/vettro`.
- Auditoria final aprovada.
- Commit e push realizados com sucesso.
- Sem merge na master.
- Sem publicação em produção.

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
- [ ] Fotografia opcional do veículo (RF-VEI-004).
- [ ] Captura pela câmera ou seleção pela galeria.
- [ ] Validação e otimização das imagens.
- [ ] Armazenamento seguro e isolamento entre assinantes.
- [ ] Substituição e exclusão da fotografia.
- [ ] Exibição da miniatura no Dashboard.
- [ ] Ícone padrão na ausência de fotografia.
- [ ] Disponibilidade offline da miniatura.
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

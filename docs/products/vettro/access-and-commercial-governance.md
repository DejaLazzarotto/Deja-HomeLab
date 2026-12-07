# VETTRO — Governança de Acesso e Comercialização

## Status

Versão: 1.1
Data: 07/12/2026
Status: Especificação homologada
Produto: VETTRO
Branch: feat/vettro

## 1. Objetivo

Estabelecer as regras de cadastramento, autenticação,
autorização, licenciamento, comercialização e governança
administrativa do VETTRO.

O VETTRO deverá funcionar como um produto comercial
independente, utilizando os recursos institucionais
da Deja Platform.

A governança administrativa e comercial deverá permanecer
centralizada na Deja Platform.

## 2. Princípios fundamentais

- Autonomia do motorista.
- Simplicidade de cadastramento.
- Ativação automatizada de contas.
- Segurança por padrão.
- Privacidade das informações.
- Isolamento entre assinantes.
- Separação entre identidade e licenciamento.
- Centralização da governança.
- Transparência comercial.
- Preservação dos dados dos usuários.
- Baixo custo operacional.
- Evolução incremental.
- Rastreabilidade das operações administrativas.

## 3. Responsabilidades

### 3.1. VETTRO

O VETTRO será responsável pela experiência do motorista.

Funcionalidades:

- Criar conta.
- Realizar login.
- Recuperar senha.
- Alterar senha.
- Consultar situação da assinatura.
- Consultar vencimentos.
- Consultar período experimental.
- Consultar período de tolerância.
- Obter informações de pagamento.
- Copiar código PIX.
- Solicitar verificação de pagamento.
- Consultar histórico pessoal.
- Exportar os próprios dados.
- Utilizar as funcionalidades operacionais autorizadas.

O motorista não deverá precisar acessar a interface
administrativa da Deja Platform.

### 3.2. Deja Platform

A Deja Platform será responsável por:

- Gerenciamento de identidades.
- Gerenciamento de usuários.
- Autenticação.
- Organizações.
- Tenants.
- Ambientes.
- Permissões.
- Catálogo de produtos e módulos.
- Licenciamento.
- Assinaturas.
- Pagamentos.
- Configurações comerciais.
- Monitoramento.
- Auditoria.
- Governança administrativa.

Os componentes institucionais existentes deverão ser
reutilizados sempre que tecnicamente adequados.

## 4. Autocadastro

### RN-ACC-001 — Cadastro independente

O motorista poderá criar sua conta diretamente
na interface do VETTRO.

Informações iniciais:

- Nome completo.
- E-mail.
- Senha.
- Confirmação de senha.
- Aceite dos termos de utilização.
- Ciência da política de privacidade.

Não solicitar informações pessoais desnecessárias
ao funcionamento inicial do produto.

### RN-ACC-002 — Identidade institucional

A identidade do usuário deverá ser administrada
pela Deja Platform.

Não criar um sistema paralelo de autenticação.

Caso o usuário já possua uma identidade institucional,
deverá ser utilizado um processo seguro de autenticação
e vinculação ao VETTRO.

Não criar usuários duplicados para o mesmo e-mail.

A vinculação não poderá ocorrer exclusivamente
pela informação de um endereço de e-mail.

### RN-ACC-003 — Confirmação de e-mail

A ativação da conta dependerá da confirmação
do endereço de e-mail.

O mecanismo deverá utilizar credenciais temporárias
de confirmação, com validade limitada e uso único.

A confirmação deverá prevenir ativações indevidas
e exposição de informações de usuários existentes.

### RN-ACC-004 — Provisionamento

Após a confirmação da identidade e a autorização
de cadastramento, a Deja Platform deverá:

1. Criar ou vincular o usuário institucional.
2. Criar ou identificar seu tenant individual.
3. Configurar o contexto institucional.
4. Vincular o usuário ao produto VETTRO.
5. Conceder as permissões iniciais.
6. Criar a licença de utilização.
7. Ativar o período experimental.
8. Registrar a operação para auditoria.

O provisionamento deverá ser transacional
ou possuir mecanismos seguros de compensação.

A repetição de uma solicitação não deverá criar
usuários, tenants ou licenças duplicadas.

### RN-ACC-005 — Controle de cadastramento

A administração deverá permitir configurar:

- Autocadastro habilitado.
- Autocadastro desabilitado.
- Ativação automática.
- Aprovação administrativa obrigatória.

Durante a homologação, o acesso poderá permanecer
restrito aos usuários autorizados pelo administrador.

Após a disponibilização comercial, a ativação
automática será o comportamento preferencial.

## 5. Autenticação

### RN-AUT-001 — Autenticação institucional

Utilizar os mecanismos existentes da Deja Platform.

Endpoints institucionais de referência:

POST /api/v1/auth/login
GET /api/v1/auth/me

A adequação dos contratos deverá ser avaliada
durante a implementação da Fase 03.

### RN-AUT-002 — Credenciais inválidas

Quando a autenticação rejeitar as credenciais,
apresentar a mensagem homologada:

Credenciais inválidas. Você pode criar uma conta
ou clicar em "Esqueceu sua senha?".

A mensagem deverá:

- Ser apresentada em vermelho.
- Possuir alinhamento centralizado.
- Permanecer acima da área de criação de conta.
- Não revelar se determinado usuário existe.

Erros de conectividade, indisponibilidade do servidor
e restrições de licenciamento deverão possuir
tratamento específico.

### RN-AUT-003 — Recuperação de senha

O usuário poderá solicitar a recuperação de senha
diretamente pelo VETTRO.

Reutilizar os mecanismos institucionais existentes,
quando disponíveis e tecnicamente adequados.

Não enviar senhas por e-mail.

Utilizar mecanismos temporários de recuperação,
com validade limitada e uso único.

Não revelar a existência de contas por meio
das respostas públicas de recuperação.

### RN-AUT-004 — Proteção das credenciais

- Não armazenar senhas em texto puro.
- Não registrar senhas em logs.
- Não disponibilizar senhas aos administradores.
- Não persistir senhas no navegador.
- Utilizar HTTPS em produção.
- Proteger os endpoints contra abuso.
- Limitar tentativas excessivas de autenticação.

## 6. Separação entre identidade e licenciamento

A existência de uma identidade válida na Deja Platform
não constitui autorização automática de utilização
do VETTRO.

O sistema deverá distinguir:

- Identidade institucional.
- Situação da conta institucional.
- Autorização de acesso ao produto.
- Propriedade dos dados.
- Licença de utilização.
- Situação financeira da assinatura.

O vencimento de uma assinatura do VETTRO não deverá
desabilitar globalmente o usuário na Deja Platform.

A suspensão comercial deverá atingir exclusivamente
a licença e as funcionalidades do VETTRO.

O usuário poderá possuir autorização para outros
produtos comerciais da plataforma.

## 7. Isolamento dos assinantes

Cada assinante deverá possuir um contexto individual
de propriedade dos dados.

O modelo institucional inicial deverá considerar:

Deja Platform
    |
Organização VETTRO
    |
Tenant individual
    |
Ambiente institucional
    |
Usuário autorizado

O modelo definitivo deverá ser validado considerando
a arquitetura institucional existente.

Todos os endpoints operacionais deverão validar:

- Identidade autenticada.
- Autorização de acesso ao produto.
- Contexto institucional.
- Propriedade dos registros.
- Permissões da operação.
- Situação do licenciamento.

Identificadores informados pelo frontend não poderão
ser considerados autorização de acesso.

O administrador comercial não deverá possuir acesso
indiscriminado aos dados pessoais e financeiros
dos motoristas.

## 8. Modelo comercial

### RN-COM-001 — Assinatura mensal

Modelo comercial:

Software como serviço por assinatura mensal.

Valor inicial homologado:

R$ 14,90 por mês.

O valor deverá ser administrado pela Deja Platform.

Não fixar valores comerciais no código do frontend.

Alterações de preço deverão possuir rastreabilidade
e respeitar as condições comerciais já contratadas.

### RN-COM-002 — Período experimental

Duração inicial:

30 dias consecutivos.

O período experimental deverá começar na ativação
da licença do usuário.

Durante esse período, o motorista terá acesso integral
às funcionalidades disponibilizadas pelo produto.

O período experimental não poderá ser reiniciado
pela reinstalação do PWA ou alteração da senha.

A administração poderá conceder prorrogações
de maneira controlada e auditável.

### RN-COM-003 — Período de tolerância

Duração inicial:

5 dias consecutivos.

O período de tolerância terá início imediatamente
após o encerramento do período experimental.

A mesma política será aplicada aos vencimentos
das assinaturas mensais.

Durante o período de tolerância:

- Manter o acesso operacional integral.
- Apresentar avisos de regularização.
- Disponibilizar pagamento via PIX.
- Apresentar contagem regressiva.
- Permitir continuar utilizando o aplicativo.

O período de tolerância não poderá ser reiniciado
por uma nova autenticação ou reinstalação do PWA.

### RN-COM-004 — Suspensão automática

Ao término do período de tolerância, caso não exista
pagamento confirmado ou autorização administrativa
válida, suspender automaticamente a licença do VETTRO.

Exemplo do ciclo comercial:

Dias 1 a 30: período experimental.
Dias 31 a 35: período de tolerância.
A partir do dia 36: licença suspensa.

A suspensão deverá ser determinada pelo servidor.

Não utilizar a data do dispositivo como referência
definitiva para o licenciamento.

### RN-COM-005 — Preservação dos dados

A suspensão comercial não deverá excluir:

- Veículos.
- Jornadas.
- Abastecimentos.
- Manutenções.
- Receitas.
- Despesas.
- Compromissos financeiros.
- Históricos.
- Registros pendentes de sincronização.

O usuário deverá manter acesso restrito para:

- Consultar seus dados.
- Exportar seus dados.
- Consultar sua assinatura.
- Realizar pagamento.
- Solicitar verificação de pagamento.
- Gerenciar suas credenciais.
- Sair da conta.

Novas operações profissionais deverão permanecer
bloqueadas enquanto a licença estiver suspensa,
ressalvadas as operações de encerramento de jornadas
e preservação de dados pendentes.

## 9. Avisos comerciais

### RN-AVI-001 — Apresentação do aviso

Após o encerramento do período experimental,
apresentar uma janela de aviso imediatamente
após o login.

O aviso também deverá ser apresentado na reabertura
do PWA quando houver uma sessão autenticada.

Durante a utilização prolongada do aplicativo,
o sistema deverá reavaliar a situação da licença
em momentos seguros.

Não interromper operações críticas em andamento.

### RN-AVI-002 — Identidade visual

A janela deverá seguir a identidade visual
homologada do VETTRO.

Elementos obrigatórios:

- Logotipo oficial.
- Título informativo.
- Mensagem comercial.
- Valor da assinatura.
- Contagem regressiva.
- Barra indicadora do prazo restante.
- Código PIX Copia e Cola.
- Botão de cópia do código PIX.
- Botão para continuar utilizando o aplicativo.

### RN-AVI-003 — Textos homologados

Título:

Seu período de teste terminou!

Mensagem:

Continue evoluindo com o VETTRO e tenha
o controle da sua atividade profissional.

Valor inicial:

R$ 14,90

Complemento:

Assinatura mensal

Botão principal:

Copiar código PIX

Botão secundário:

Continuar utilizando mesmo assim

Aviso:

Após esse prazo, seu acesso operacional será
suspenso caso o pagamento não seja confirmado.

Nas renovações mensais, adaptar o título
para informar o vencimento da assinatura.

### RN-AVI-004 — Contagem regressiva

Apresentar a quantidade de dias restantes
para regularização da assinatura.

Sequência:

5 dias restantes.
4 dias restantes.
3 dias restantes.
2 dias restantes.
1 dia restante.
Prazo encerrado.

Quando restar apenas um dia, apresentar
uma mensagem de maior destaque:

Último dia para regularização.

A contagem deverá ser calculada pelo servidor
com base no prazo real de vencimento.

A informação deverá ser atualizada sempre
que a situação comercial for consultada.

Também deverá ser apresentada a data e hora
limite de regularização, evitando ambiguidades
sobre o encerramento do prazo.

### RN-AVI-005 — Indicador visual

Utilizar uma barra com cinco segmentos.

A quantidade de segmentos ativos deverá
corresponder aos dias restantes.

Referência visual:

5 dias: cinco segmentos ativos.
4 dias: quatro segmentos ativos.
3 dias: três segmentos ativos.
2 dias: dois segmentos ativos.
1 dia: um segmento ativo.
0 dias: nenhum segmento ativo.

Cores:

5, 4 e 3 dias: amarelo.
2 dias: laranja.
1 dia: vermelho.
0 dias: vermelho e indicação de suspensão.

As cores não deverão constituir o único mecanismo
de comunicação da situação da assinatura.

### RN-AVI-006 — Continuidade durante a tolerância

O botão:

Continuar utilizando mesmo assim

Deverá fechar a janela de aviso e permitir
o acesso normal ao aplicativo.

A ação não deverá:

- Alterar a data de vencimento.
- Reiniciar a contagem regressiva.
- Prorrogar a licença.
- Registrar confirmação de pagamento.
- Impedir avisos em acessos posteriores.

### RN-AVI-007 — Encerramento da tolerância

Após o encerramento do prazo, remover o botão:

Continuar utilizando mesmo assim

Apresentar a mensagem:

Sua assinatura está suspensa.

Informar que os dados permanecem preservados
e disponibilizar as opções de regularização.

## 10. Pagamentos via PIX

### RN-PAG-001 — Forma inicial de pagamento

A forma inicial de pagamento será PIX.

O sistema deverá disponibilizar um código
PIX Copia e Cola válido.

O código deverá representar o valor devido
e utilizar os dados comerciais configurados
pela administração.

Não utilizar códigos ilustrativos em produção.

### RN-PAG-002 — Cópia do código

O botão:

Copiar código PIX

Deverá copiar integralmente o código para
a área de transferência do dispositivo.

Após a operação bem-sucedida, apresentar:

Código PIX copiado com sucesso.

Quando a cópia automática não estiver disponível,
permitir a seleção e cópia manual do código.

### RN-PAG-003 — Identificação dos pagamentos

Cada cobrança deverá possuir um registro interno.

Informações mínimas:

- Identificador da cobrança.
- Identificador do assinante.
- Identificador da licença.
- Período de referência.
- Valor.
- Data de emissão.
- Data de vencimento.
- Situação.
- Identificador da transação PIX, quando disponível.
- Data de confirmação.
- Responsável pela confirmação.

A identificação deverá prevenir confirmações
duplicadas ou atribuições incorretas de pagamentos.

### RN-PAG-004 — Confirmação inicial

A confirmação do pagamento deverá ser automática,
utilizando a integração institucional com o Mercado Pago.

O processamento deverá utilizar webhooks,
consulta oficial do pagamento e conciliação periódica.

A confirmação administrativa manual deverá permanecer
disponível exclusivamente como mecanismo de contingência.

Os detalhes técnicos estão definidos no documento
payment-integration.md.

A confirmação deverá:

1. Registrar o pagamento.
2. Atualizar a situação da cobrança.
3. Ativar ou renovar a licença.
4. Atualizar o próximo vencimento.
5. Registrar a operação para auditoria.

### RN-PAG-005 — Solicitação de verificação

Disponibilizar o botão:

Já realizei o pagamento

A ação deverá solicitar a verificação do pagamento.

A solicitação não poderá liberar automaticamente
a licença sem confirmação financeira.

O sistema deverá apresentar a situação
da solicitação ao motorista.

### RN-PAG-006 — Evolução da cobrança

Implementar a integração financeira institucional
com o Mercado Pago antes do lançamento comercial.

Prever evolução futura para outros provedores
e modalidades de pagamento.

Possibilidades:

- Cobranças PIX dinâmicas.
- Identificação automática das transações.
- QR Code.
- Confirmação por webhook.
- Conciliação automática.
- Renovação automatizada.
- Indicadores financeiros.

A integração não deverá exigir reconstrução
do modelo de licenciamento.

Nenhum serviço financeiro pago deverá ser
contratado sem autorização.

## 11. Renovação e reativação

### RN-LIC-001 — Renovação

A confirmação do pagamento deverá conceder
o período mensal correspondente.

Pagamentos antecipados não deverão eliminar
dias de utilização previamente adquiridos.

### RN-LIC-002 — Reativação

Uma licença suspensa deverá ser reativada
automaticamente após a confirmação válida
do pagamento correspondente.

Não exigir reinstalação do aplicativo.

Não exigir criação de uma nova conta.

Preservar todos os dados anteriormente registrados.

### RN-LIC-003 — Estados comerciais

Estados iniciais propostos:

pending_activation
    Aguardando ativação.

trial
    Período experimental.

grace_period
    Período de tolerância.

active
    Assinatura ativa.

suspended
    Suspensão comercial.

complimentary
    Licença de cortesia.

blocked
    Bloqueio administrativo.

cancelled
    Assinatura cancelada.

A implementação definitiva deverá distinguir
o estado da licença, o estado da cobrança
e a situação da identidade institucional.

## 12. Governança administrativa

### RF-GOV-001 — Módulo administrativo

Disponibilizar na Deja Platform um módulo
de administração comercial do VETTRO.

A identidade visual administrativa deverá
seguir os padrões institucionais da plataforma.

O motorista não deverá possuir acesso
às funcionalidades administrativas.

### RF-GOV-002 — Gerenciamento de usuários

Permitir aos administradores autorizados:

- Consultar usuários cadastrados.
- Consultar dados cadastrais necessários.
- Consultar data de cadastramento.
- Consultar data de ativação.
- Consultar último acesso.
- Consultar situação comercial.
- Consultar situação de licenciamento.
- Autorizar acesso ao VETTRO.
- Suspender acesso ao VETTRO.
- Revogar sessões quando aplicável.
- Bloquear e desbloquear licenças.
- Conceder períodos experimentais.
- Prorrogar períodos experimentais.
- Conceder licenças de cortesia.
- Consultar histórico administrativo.

### RF-GOV-003 — Gerenciamento comercial

Permitir:

- Configurar valor da assinatura.
- Configurar período experimental.
- Configurar período de tolerância.
- Configurar autocadastro.
- Configurar aprovação administrativa.
- Configurar informações de pagamento.
- Consultar cobranças.
- Consultar pagamentos.
- Confirmar pagamentos.
- Consultar solicitações de verificação.
- Renovar licenças.
- Conceder cortesias.
- Consultar vencimentos.
- Consultar suspensões.
- Consultar histórico comercial.

### RF-GOV-004 — Dashboard administrativo

Indicadores iniciais:

- Total de usuários cadastrados.
- Usuários aguardando ativação.
- Usuários em período experimental.
- Usuários em período de tolerância.
- Assinantes ativos.
- Assinaturas suspensas.
- Licenças de cortesia.
- Usuários bloqueados.
- Assinaturas canceladas.
- Novos cadastros por período.
- Pagamentos confirmados.
- Pagamentos pendentes.
- Receita mensal realizada.
- Receita mensal recorrente estimada.
- Taxa de conversão do período experimental.

A receita efetivamente recebida deverá ser
diferenciada da receita recorrente estimada.

### RF-GOV-005 — Permissões administrativas

Aplicar o princípio do menor privilégio.

Separar, quando necessário:

- Administração institucional.
- Administração comercial.
- Operação financeira.
- Atendimento ao usuário.
- Auditoria.
- Consulta de indicadores.

Nenhuma permissão administrativa deverá
possibilitar a recuperação de senhas.

A administração comercial não deverá conceder
acesso indiscriminado aos registros financeiros
pessoais dos motoristas.

## 13. Configuração comercial inicial

Parâmetros homologados:

- Modelo: assinatura mensal.
- Valor mensal: R$ 14,90.
- Período experimental: 30 dias.
- Período de tolerância: 5 dias.
- Contagem regressiva: habilitada.
- Pagamento: PIX Copia e Cola.
- Confirmação financeira: automática pelo Mercado Pago.
- Suspensão: automática.
- Reativação: automática após confirmação.
- Autocadastro: configurável.
- Confirmação de e-mail: obrigatória.
- Aprovação administrativa: configurável.
- Cortesias: permitidas.
- Prorrogações: permitidas.
- Preservação dos dados: obrigatória.
- Consulta após suspensão: permitida.
- Exportação após suspensão: permitida.

Não estabelecer inicialmente um limite
comercial para a quantidade de veículos.

Os parâmetros deverão ser centralizados
na Deja Platform.

## 14. Licenciamento e operação offline

### RN-OFF-001 — Primeira autenticação

A primeira autenticação dependerá de conexão
com a Deja Platform.

### RN-OFF-002 — Autorização local

A operação offline deverá respeitar uma autorização
local emitida ou validada pelo servidor.

A autorização deverá possuir validade limitada.

A duração definitiva deverá ser estabelecida
durante a implementação da segurança.

### RN-OFF-003 — Revalidação

Revalidar a licença quando:

- O aplicativo recuperar a conexão.
- O usuário realizar login.
- O aplicativo for reaberto com conectividade.
- A autorização local atingir seu prazo de validade.

Não confiar exclusivamente no relógio do dispositivo.

A impossibilidade de revogação imediata de uma
autorização em um dispositivo desconectado deverá
ser considerada na política de segurança.

### RN-OFF-004 — Preservação operacional

A expiração da licença ou da sessão não deverá
provocar a perda de registros locais.

Uma jornada em andamento deverá possuir
mecanismo seguro de encerramento.

Registros pendentes deverão ser preservados
e sincronizados mediante autorização específica.

Após o encerramento das operações pendentes,
novas jornadas deverão respeitar a licença vigente.

## 15. Auditoria

Registrar operações relevantes:

- Criação de conta.
- Ativação de conta.
- Vinculação ao produto.
- Provisionamento institucional.
- Alteração de permissões.
- Início do período experimental.
- Prorrogação de período experimental.
- Início do período de tolerância.
- Suspensão.
- Bloqueio.
- Desbloqueio.
- Reativação.
- Concessão de cortesia.
- Emissão de cobrança.
- Solicitação de verificação.
- Confirmação de pagamento.
- Alteração de preço.
- Alteração dos parâmetros comerciais.
- Revogação de sessões.

Informações mínimas:

- Data e hora.
- Identificador do usuário afetado.
- Identificador do responsável.
- Tipo de operação.
- Estado anterior.
- Novo estado.
- Justificativa, quando aplicável.
- Identificador de correlação.

Não registrar credenciais ou informações
financeiras pessoais desnecessárias.

Os registros de auditoria deverão possuir
proteção contra alterações indevidas.

## 16. Segurança e privacidade

O produto deverá possuir:

- Controle de acesso no backend.
- Isolamento entre assinantes.
- Proteção das credenciais.
- Proteção das sessões.
- Proteção contra enumeração de usuários.
- Proteção contra abuso de autocadastro.
- Proteção contra duplicação de licenças.
- Proteção contra manipulação de pagamentos.
- Proteção contra alteração indevida de vencimentos.
- Controle de permissões administrativas.
- Rastreabilidade das alterações relevantes.
- Política de retenção de dados.
- Mecanismos de exportação.
- Mecanismos de atendimento às solicitações
  relacionadas aos dados pessoais.

Os requisitos detalhados deverão ser consolidados
no documento security-and-privacy.md.

## 17. Testes obrigatórios

Validar, no mínimo:

- Cadastro de novo usuário.
- Confirmação de e-mail.
- Ativação de conta.
- Vinculação de identidade existente.
- Prevenção de duplicidades.
- Provisionamento institucional.
- Autenticação válida.
- Autenticação inválida.
- Recuperação de senha.
- Isolamento entre assinantes.
- Controle de permissões.
- Início do período experimental.
- Encerramento do período experimental.
- Início do período de tolerância.
- Contagem regressiva de 5 a 0 dias.
- Apresentação dos avisos comerciais.
- Cópia do código PIX.
- Continuidade durante a tolerância.
- Suspensão automática.
- Bloqueio de novas operações.
- Consulta de dados após suspensão.
- Exportação de dados após suspensão.
- Preservação de jornadas em andamento.
- Preservação de registros offline.
- Solicitação de verificação de pagamento.
- Confirmação administrativa.
- Prevenção de pagamentos duplicados.
- Renovação.
- Reativação.
- Prorrogação administrativa.
- Licenças de cortesia.
- Bloqueio administrativo.
- Revogação de sessões.
- Manipulação da data do dispositivo.
- Operações concorrentes.
- Auditoria.
- Regressão das aplicações institucionais.

## 18. Estratégia de implementação

### Fase 02

- Preservar a tela de login homologada.
- Manter comportamento visual temporário.
- Consolidar os requisitos comerciais.
- Não implementar autenticação simulada como real.
- Não realizar cobranças.

### Fase 03

- Auditar os componentes institucionais existentes.
- Integrar autenticação.
- Definir o contexto institucional.
- Implementar autorização.
- Implementar isolamento dos assinantes.
- Implementar gerenciamento seguro de sessão.
- Definir o provisionamento de contas.
- Estabelecer o modelo inicial de licenciamento.
- Implementar ou reutilizar mecanismos de ativação
  e recuperação de senha.
- Implementar testes de segurança e regressão.

### Etapas comerciais posteriores

- Implementar o módulo administrativo comercial.
- Implementar os avisos de vencimento.
- Implementar a contagem regressiva.
- Implementar PIX Copia e Cola.
- Implementar confirmação automática pelo Mercado Pago.
- Implementar conciliação financeira automática.
- Implementar confirmação administrativa de contingência.
- Implementar suspensão e reativação.
- Implementar indicadores comerciais.
- Avaliar integração futura com provedores
  de pagamento.

Todas as funcionalidades necessárias à operação
comercial deverão estar homologadas antes da
disponibilização pública do produto.

## 19. Decisões técnicas pendentes

- Auditoria definitiva dos componentes institucionais.
- Modelo físico das entidades de licenciamento.
- Contratos dos endpoints de autocadastro.
- Mecanismo de envio e confirmação de e-mail.
- Política definitiva de sessões.
- Validade das autorizações offline.
- Estratégia de identificação dos pagamentos PIX.
- Política de vencimentos em meses de duração diferente.
- Tratamento dos pagamentos realizados após suspensão.
- Política de cancelamento.
- Política de retenção e exclusão de dados.
- Periodicidade e estratégia da conciliação automática.
- Termos de utilização.
- Política de privacidade.

As decisões pendentes não deverão modificar
as regras comerciais homologadas sem aprovação
expressa do responsável pelo produto.

## 20. Governança do desenvolvimento

- Desenvolver na branch específica do VETTRO.
- Preservar os componentes institucionais existentes.
- Não duplicar serviços sem justificativa técnica.
- Documentar decisões arquiteturais.
- Implementar testes automatizados.
- Executar testes de regressão.
- Realizar homologação local.
- Versionar as alterações no GitHub.
- Não publicar em produção sem autorização expressa.

## 21. Homologação

As regras comerciais deste documento foram
consolidadas a partir das decisões homologadas
em 07/12/2026.

Responsável pelo produto:

Dejair Lazzarotto.

VETTRO — Dirija. Controle. Evolua.


## 22. Revisão 1.1 — Integração financeira

Data: 07/12/2026.

Decisões homologadas:

- Mercado Pago como provedor financeiro inicial.
- PIX dinâmico individual por cobrança.
- Geração automática de cobranças.
- Confirmação automática por webhook.
- Conciliação financeira automática.
- Renovação automática das assinaturas.
- Reativação automática das licenças.
- Confirmação manual exclusivamente como contingência.
- Integração financeira institucional e reutilizável.
- Automação obrigatória antes do lançamento comercial.
- PIX Automático recorrente como evolução futura.

O documento payment-integration.md constitui
a referência técnica complementar obrigatória
para a implementação financeira.

Em caso de divergência sobre o processamento
de pagamentos, prevalecem as decisões homologadas
nesta revisão e no documento payment-integration.md.

As demais regras comerciais permanecem inalteradas.

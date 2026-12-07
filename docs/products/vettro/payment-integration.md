# VETTRO — Integração Financeira e Pagamentos

## Status

Versão: 1.0
Data: 07/12/2026
Status: Especificação homologada
Produto: VETTRO
Branch: feat/vettro
Provedor inicial: Mercado Pago

## 1. Objetivo

Estabelecer a arquitetura de integração financeira
necessária à comercialização automatizada do VETTRO.

O sistema deverá automatizar a emissão de cobranças,
a confirmação de pagamentos, a renovação de assinaturas
e a reativação de licenças.

A integração financeira deverá ser institucional,
permitindo sua reutilização por futuros produtos
comerciais da Deja Platform.

## 2. Decisão institucional

O Mercado Pago foi aprovado como primeiro provedor
de pagamentos da Deja Platform.

A integração deverá utilizar os mecanismos oficiais
disponibilizados pelo provedor.

O responsável pelo produto já possui relacionamento
comercial com o Mercado Pago.

A adequação da conta existente para recebimentos
comerciais deverá ser validada antes da publicação.

Não contratar serviços adicionais sem autorização.

## 3. Princípios arquiteturais

- Automação financeira.
- Independência do provedor.
- Segurança por padrão.
- Baixo custo operacional.
- Rastreabilidade.
- Idempotência.
- Conciliação financeira.
- Isolamento entre assinantes.
- Reutilização institucional.
- Preservação das aplicações existentes.
- Confirmação financeira pelo servidor.
- Ausência de credenciais financeiras no frontend.

## 4. Arquitetura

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

A comunicação entre o VETTRO e o Mercado Pago
deverá ocorrer exclusivamente por intermédio
do backend institucional.

Não realizar chamadas autenticadas diretamente
do frontend para o provedor financeiro.

A integração não deverá ser implementada
exclusivamente dentro do domínio VETTRO.

## 5. Modelo comercial homologado

- Mensalidade: R$ 14,90.
- Período experimental: 30 dias.
- Período de tolerância: 5 dias.
- Forma inicial de pagamento: PIX.
- Modalidade: PIX dinâmico.
- Geração de cobrança: automática.
- Confirmação de pagamento: automática.
- Renovação da licença: automática.
- Suspensão por inadimplência: automática.
- Reativação após pagamento: automática.
- Confirmação administrativa: contingência.

Os parâmetros comerciais deverão ser configuráveis
pela Deja Platform.

Não fixar valores comerciais no frontend.

## 6. PIX dinâmico

Cada cobrança deverá possuir um identificador
individual e rastreável.

A cobrança deverá ser vinculada a:

- Produto.
- Assinante.
- Tenant.
- Assinatura.
- Licença.
- Período de referência.
- Valor devido.

O sistema deverá solicitar ao Mercado Pago
a geração da cobrança PIX correspondente.

O código PIX Copia e Cola deverá ser armazenado
e disponibilizado ao assinante autorizado.

O sistema poderá disponibilizar QR Code
como opção complementar.

Não utilizar um código PIX genérico compartilhado
indiscriminadamente entre todos os assinantes.

## 7. Geração automática de cobranças

### RN-PAY-001 — Encerramento do período experimental

Ao término dos 30 dias de utilização gratuita,
o sistema deverá gerar automaticamente
a primeira cobrança mensal.

O valor deverá respeitar as condições comerciais
vigentes para o assinante.

A cobrança deverá permanecer vinculada
à licença correspondente.

### RN-PAY-002 — Renovação mensal

Ao atingir o vencimento de uma assinatura,
o sistema deverá gerar a cobrança correspondente
ao próximo período.

Não criar cobranças duplicadas para o mesmo
assinante e período de referência.

### RN-PAY-003 — Reutilização da cobrança

Durante o período de tolerância, apresentar
a cobrança válida já existente.

Não gerar uma nova cobrança a cada login
ou reabertura do aplicativo.

Quando uma cobrança expirar tecnicamente,
permitir sua substituição controlada.

A substituição não deverá reiniciar
o período de tolerância.

## 8. Experiência do motorista

Durante o período de tolerância, apresentar:

- Logotipo oficial do VETTRO.
- Mensagem de encerramento do período experimental
  ou vencimento da assinatura.
- Valor devido.
- Data e hora limite de regularização.
- Contagem regressiva.
- Barra indicadora do prazo restante.
- Código PIX Copia e Cola.
- Botão Copiar código PIX.
- Botão Continuar utilizando mesmo assim.

O botão Continuar utilizando mesmo assim
deverá desaparecer após o encerramento
do período de tolerância.

Após a confirmação financeira, remover
automaticamente o aviso comercial.

O usuário não deverá precisar reinstalar
o aplicativo ou criar outra conta.

## 9. Confirmação automática por webhook

### RN-PAY-004 — Recebimento de notificações

A Deja Platform deverá disponibilizar um endpoint
institucional para recebimento das notificações
de pagamento do Mercado Pago.

O contrato definitivo deverá respeitar
a documentação oficial vigente do provedor.

O endpoint deverá:

- Validar a autenticidade da notificação.
- Validar os identificadores recebidos.
- Prevenir processamento duplicado.
- Registrar o recebimento.
- Consultar a situação oficial do pagamento.
- Atualizar a cobrança correspondente.
- Registrar o resultado para auditoria.

Uma notificação recebida não deverá ser
considerada isoladamente como comprovação
definitiva de pagamento.

### RN-PAY-005 — Validação financeira

Antes da liberação da licença, confirmar:

- Identificador do pagamento.
- Identificador da cobrança.
- Referência interna.
- Valor efetivamente pago.
- Moeda.
- Situação oficial do pagamento.
- Conta recebedora.
- Correspondência com o assinante.
- Ausência de processamento anterior.

Não liberar assinaturas com base exclusivamente
em informações fornecidas pelo frontend.

### RN-PAY-006 — Processamento idempotente

O recebimento repetido de uma notificação
não deverá provocar:

- Duplicação de pagamentos.
- Duplicação de receitas.
- Renovação indevida da assinatura.
- Prorrogação indevida da licença.
- Duplicação de registros financeiros.

O processamento deverá suportar notificações
duplicadas e recebidas fora de ordem.

## 10. Conciliação automática

A confirmação dos pagamentos não deverá
depender exclusivamente de webhooks.

Implementar mecanismo periódico de conciliação
das cobranças pendentes junto ao Mercado Pago.

Objetivos:

- Recuperar notificações não recebidas.
- Identificar pagamentos confirmados.
- Identificar divergências financeiras.
- Identificar cobranças expiradas.
- Atualizar situações inconsistentes.
- Garantir a regularização das licenças.

A periodicidade deverá ser configurável
e respeitar os limites operacionais do provedor.

Falhas temporárias deverão possuir mecanismos
controlados de novas tentativas.

## 11. Renovação e reativação

Após a confirmação válida do pagamento:

1. Registrar o pagamento.
2. Atualizar a cobrança.
3. Registrar a receita realizada.
4. Atualizar a assinatura.
5. Ativar ou renovar a licença.
6. Calcular o próximo vencimento.
7. Registrar a operação para auditoria.
8. Disponibilizar a nova situação ao VETTRO.

A confirmação financeira deverá produzir
uma única renovação para o período correspondente.

Pagamentos antecipados deverão preservar
os dias de utilização previamente adquiridos.

O pagamento não deverá remover um bloqueio
administrativo ou de segurança independente
da suspensão comercial.

## 12. Suspensão automática

Ao término dos cinco dias de tolerância,
caso não exista pagamento confirmado
ou autorização administrativa válida,
suspender a licença do VETTRO.

A suspensão deverá:

- Bloquear novas operações profissionais.
- Preservar os dados do motorista.
- Permitir consulta aos próprios registros.
- Permitir exportação.
- Permitir pagamento.
- Permitir recuperação de senha.
- Preservar registros offline pendentes.
- Permitir encerramento seguro de jornadas
  anteriormente iniciadas.

Não desabilitar globalmente a identidade
do usuário na Deja Platform.

A confirmação posterior do pagamento deverá
regularizar automaticamente a licença,
respeitando eventuais bloqueios administrativos.

## 13. Contingência administrativa

A Deja Platform deverá disponibilizar mecanismos
de intervenção administrativa autorizada.

Funcionalidades:

- Consultar cobranças.
- Consultar pagamentos.
- Consultar notificações recebidas.
- Consultar falhas de integração.
- Solicitar nova conciliação.
- Reprocessar notificações.
- Confirmar pagamentos verificados manualmente.
- Prorrogar períodos de tolerância.
- Conceder licenças de cortesia.
- Registrar justificativas administrativas.

A confirmação manual deverá permanecer
como mecanismo de contingência.

Toda intervenção deverá possuir auditoria.

A indisponibilidade do provedor financeiro
não deverá provocar perda dos dados do motorista.

A política de tolerância excepcional em caso
de indisponibilidade financeira deverá ser definida
antes da disponibilização comercial.

## 14. Solicitação de verificação

Disponibilizar ao motorista a opção:

Já realizei o pagamento

A ação deverá solicitar uma nova consulta
da situação financeira da cobrança.

Não exigir o envio de comprovantes
quando a confirmação automática estiver disponível.

A solicitação deverá respeitar limites
de frequência e proteção contra abuso.

O acionamento do botão não poderá liberar
a licença sem confirmação financeira válida.

## 15. Modelo de informações financeiras

### 15.1. Cobrança

Informações mínimas:

- Identificador interno.
- Produto.
- Assinante.
- Tenant.
- Assinatura.
- Licença.
- Período de referência.
- Valor.
- Moeda.
- Provedor financeiro.
- Identificador externo.
- Referência externa.
- Código PIX Copia e Cola.
- Data de emissão.
- Data de vencimento.
- Data de expiração do PIX.
- Situação.
- Data da última atualização.

### 15.2. Pagamento

Informações mínimas:

- Identificador interno.
- Identificador da cobrança.
- Identificador externo do pagamento.
- Valor bruto.
- Tarifa financeira.
- Valor líquido.
- Moeda.
- Situação.
- Data de confirmação.
- Data de disponibilização financeira.
- Origem da confirmação.
- Identificador de correlação.

As tarifas e valores líquidos deverão utilizar
informações efetivamente fornecidas pelo provedor.

Não utilizar estimativas de tarifas como
registros financeiros realizados.

### 15.3. Notificação financeira

Informações mínimas:

- Identificador.
- Provedor.
- Tipo de evento.
- Identificador externo.
- Data de recebimento.
- Situação do processamento.
- Quantidade de tentativas.
- Resultado.
- Último erro.
- Identificador de correlação.

Não armazenar informações sensíveis
desnecessárias ao processamento e à auditoria.

## 16. Estados financeiros

Estados internos preliminares das cobranças:

pending
    Aguardando pagamento.

processing
    Em processamento.

paid
    Pagamento confirmado.

expired
    Cobrança expirada.

cancelled
    Cobrança cancelada.

refunded
    Pagamento devolvido.

failed
    Falha no processamento.

Os estados internos deverão ser independentes
dos nomes utilizados pelo Mercado Pago.

A camada de integração deverá realizar
o mapeamento entre os estados externos
e os estados institucionais.

As situações de devolução, divergência
e pagamento duplicado deverão possuir
tratamento administrativo e rastreabilidade.

## 17. Segurança da integração

- Utilizar HTTPS em produção.
- Validar a autenticidade dos webhooks.
- Proteger credenciais do Mercado Pago.
- Não armazenar tokens no frontend.
- Não versionar credenciais no GitHub.
- Não registrar tokens em logs.
- Separar credenciais de teste e produção.
- Utilizar mecanismos de idempotência.
- Validar valores e identificadores.
- Proteger endpoints administrativos.
- Limitar tentativas excessivas.
- Restringir permissões financeiras.
- Registrar operações relevantes.
- Aplicar o princípio do menor privilégio.

As credenciais deverão permanecer
exclusivamente no ambiente seguro do backend.

A estratégia de armazenamento deverá respeitar
o padrão institucional da Deja Platform.

## 18. Ambientes

### Desenvolvimento e homologação

Utilizar os mecanismos de teste disponibilizados
oficialmente pelo Mercado Pago.

Não realizar cobranças reais durante os testes
automatizados.

Utilizar dados fictícios e credenciais específicas
do ambiente de homologação.

### Produção

Utilizar credenciais comerciais autorizadas.

A ativação da integração em produção dependerá de:

- Homologação funcional.
- Homologação financeira.
- Testes de segurança.
- Validação dos webhooks.
- Validação da conta recebedora.
- Validação das tarifas comerciais.
- Validação da conciliação.
- Aprovação expressa do responsável.

## 19. Governança financeira

A interface administrativa da Deja Platform
deverá permitir consultar:

- Cobranças emitidas.
- Cobranças pendentes.
- Pagamentos confirmados.
- Pagamentos rejeitados.
- Pagamentos devolvidos.
- Cobranças expiradas.
- Receita bruta.
- Tarifas financeiras.
- Receita líquida.
- Assinaturas renovadas.
- Licenças suspensas.
- Licenças reativadas.
- Falhas de integração.
- Histórico de conciliação.

Diferenciar receita realizada de receita prevista.

A administração deverá permitir consultar
os indicadores por produto e período.

## 20. Independência do provedor

O Mercado Pago será o primeiro provedor financeiro.

A arquitetura deverá prever uma interface
institucional de integração de pagamentos.

Responsabilidades preliminares:

- Criar cobrança.
- Consultar cobrança.
- Consultar pagamento.
- Obter código PIX.
- Validar notificação.
- Interpretar estados externos.
- Cancelar cobrança quando aplicável.
- Conciliar pagamentos.
- Consultar informações financeiras.

Não implementar outros provedores
sem necessidade comprovada.

Não criar abstrações excessivas
antes da validação da implementação inicial.

## 21. PIX Automático recorrente

O PIX dinâmico será a modalidade inicial.

O motorista deverá realizar voluntariamente
o pagamento de cada mensalidade.

A confirmação e renovação serão automatizadas,
mas o débito na conta do motorista não será
automático nesta primeira implementação.

A arquitetura deverá permitir futura evolução
para modalidades recorrentes autorizadas
pelo próprio assinante.

Essa evolução dependerá da disponibilidade
dos serviços do provedor, das condições comerciais
e de aprovação específica do responsável.

Não realizar débitos recorrentes sem
autorização expressa do assinante.

## 22. Testes obrigatórios

- Criação automática de cobrança.
- Geração de PIX Copia e Cola.
- Reutilização de cobrança existente.
- Prevenção de cobranças duplicadas.
- Expiração de cobrança.
- Substituição controlada de cobrança.
- Recebimento de webhook válido.
- Rejeição de webhook inválido.
- Notificações duplicadas.
- Notificações fora de ordem.
- Confirmação de pagamento.
- Divergência de valor.
- Divergência de identificação.
- Divergência de moeda.
- Conciliação automática.
- Recuperação de notificações perdidas.
- Indisponibilidade temporária do provedor.
- Renovação automática.
- Suspensão automática.
- Reativação automática.
- Preservação de bloqueios administrativos.
- Preservação dos dados do assinante.
- Confirmação manual de contingência.
- Auditoria financeira.
- Isolamento entre assinantes.
- Proteção das credenciais.
- Regressão das aplicações institucionais.

## 23. Estratégia de implementação

A implementação deverá ocorrer de forma incremental.

Etapa 1:

- Auditar Billing e Licensing existentes.
- Validar a estrutura institucional.
- Definir o modelo financeiro.
- Definir contratos internos.
- Preparar os testes.

Etapa 2:

- Implementar o adaptador Mercado Pago.
- Configurar o ambiente de homologação.
- Gerar cobranças PIX.
- Consultar pagamentos.
- Implementar webhooks.
- Implementar idempotência.

Etapa 3:

- Implementar conciliação.
- Integrar pagamentos e licenciamento.
- Implementar renovação.
- Implementar suspensão.
- Implementar reativação.

Etapa 4:

- Implementar interfaces administrativas.
- Implementar avisos comerciais no VETTRO.
- Implementar contagem regressiva.
- Implementar PIX Copia e Cola.
- Implementar indicadores financeiros.

Etapa 5:

- Executar testes integrados.
- Executar testes de regressão.
- Realizar homologação financeira.
- Validar condições comerciais.
- Preparar publicação autorizada.

A automação dos pagamentos constitui requisito
obrigatório para o lançamento comercial do VETTRO.

A confirmação manual não deverá constituir
o fluxo financeiro principal.

## 24. Decisões técnicas pendentes

- Validação da conta comercial existente.
- Tarifas efetivas do Mercado Pago.
- Modalidade oficial de integração.
- Contratos definitivos da API.
- Configuração das credenciais.
- Contrato definitivo dos webhooks.
- Periodicidade da conciliação.
- Política de expiração das cobranças.
- Política de devoluções.
- Tratamento de pagamentos excedentes.
- Tratamento de pagamentos duplicados.
- Política de indisponibilidade financeira.
- Definição dos vencimentos mensais.
- Avaliação futura do PIX Automático.

Consultar a documentação oficial vigente
do Mercado Pago antes da implementação.

## 25. Referências

Documentação institucional:

- access-and-commercial-governance.md
- functional-requirements.md
- business-rules.md
- technical-architecture.md
- development-roadmap.md

Documentação oficial do provedor:

https://www.mercadopago.com.br/developers/pt

## 26. Homologação

Provedor financeiro aprovado: Mercado Pago.

Modalidade inicial: PIX dinâmico.

Geração de cobrança: automática.

Confirmação de pagamento: automática.

Renovação e reativação: automáticas.

Contingência administrativa: obrigatória.

Data da aprovação: 07/12/2026.

Responsável pelo produto:

Dejair Lazzarotto.

VETTRO — Dirija. Controle. Evolua.

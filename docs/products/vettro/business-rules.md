# VETTRO — Regras de Negócio

## Status

Versão: 1.1
Data: 06/12/2026
Status: Especificação inicial

## 1. Princípios fundamentais

O VETTRO deverá produzir informações financeiras
confiáveis, rastreáveis e compreensíveis.

O sistema deverá distinguir:

- Valores efetivamente recebidos.
- Valores efetivamente pagos.
- Custos operacionais.
- Custos estimados.
- Provisões financeiras.
- Depreciação patrimonial.
- Compromissos futuros.

Nenhum lançamento deverá ser contabilizado duas vezes
dentro do mesmo indicador.

Informações estimadas deverão ser identificadas
explicitamente como estimativas.

A ausência de informação não deverá ser interpretada
automaticamente como valor zero.

## 2. Jornadas

### RN-JOR-001 — Jornada ativa

Cada motorista poderá possuir somente uma jornada ativa.

Uma jornada poderá apresentar os seguintes estados:

- Em andamento.
- Pausada.
- Encerrada.
- Cancelada.

O estado da sincronização deverá ser independente
do estado operacional da jornada.

### RN-JOR-002 — Quilometragem

Distância percorrida:

Hodômetro final - Hodômetro inicial

O hodômetro final não poderá ser inferior ao inicial.

O sistema deverá identificar inconsistências entre
os registros de quilometragem do mesmo veículo.

Deslocamentos particulares identificados pelo motorista
deverão ser descontados da quilometragem profissional.

Correções deverão possuir rastreabilidade.

### RN-JOR-003 — Tempo trabalhado

Tempo total:

Horário de encerramento - Horário de início

Tempo efetivo de trabalho:

Tempo total - Pausas registradas

O tempo de espera por corridas deverá ser considerado
tempo de trabalho quando o motorista estiver disponível.

### RN-JOR-004 — Jornadas noturnas

Uma jornada poderá começar em um dia e terminar
no dia seguinte.

Os registros deverão preservar suas datas e horários reais.

A jornada será identificada pela data de início.

Indicadores por faixa horária deverão considerar
os períodos efetivamente trabalhados.

### RN-JOR-005 — Encerramento

O encerramento da jornada não dependerá
da disponibilidade dos dados da Uber.

Uma jornada poderá ser encerrada com diagnóstico parcial.

O diagnóstico deverá ser recalculado quando novas
informações forem importadas ou corrigidas.

## 3. Receitas

### RN-REC-001 — Receita profissional

A receita profissional deverá considerar:

- Remuneração das corridas.
- Gorjetas.
- Bonificações.
- Incentivos.
- Compensações.
- Ajustes financeiros.
- Outras receitas profissionais.

Reembolsos deverão ser identificados separadamente.

### RN-REC-002 — Valores da plataforma

O sistema deverá utilizar preferencialmente
a remuneração atribuída ao motorista.

Taxas já descontadas pela plataforma não deverão
ser descontadas novamente.

O valor pago pelo passageiro não deverá ser confundido
com a receita do motorista.

### RN-REC-003 — Corridas em dinheiro

Valores recebidos diretamente do passageiro deverão
integrar a receita profissional quando aplicável.

O repasse posterior da plataforma deverá ser tratado
como movimentação financeira, e não como nova receita.

### RN-REC-004 — Receita provisória

O motorista poderá informar manualmente o valor
dos ganhos apresentados pela plataforma.

Esse valor será classificado como provisório
até sua confirmação ou conciliação.

### RN-REC-005 — Conciliação

Quando um arquivo oficial for importado, o sistema
deverá identificar valores anteriormente registrados.

A receita importada não deverá ser somada
automaticamente à receita provisória correspondente.

Divergências deverão ser apresentadas ao motorista.

## 4. Abastecimentos

### RN-ABA-001 — Valor do abastecimento

Valor total:

Quantidade de litros x Valor por litro

Quando necessário, o sistema deverá permitir
o valor total informado no comprovante.

Diferenças de arredondamento deverão ser tratadas.

### RN-ABA-002 — Consumo real

O cálculo deverá utilizar intervalos entre
abastecimentos completos consecutivos.

Consumo médio:

Distância percorrida no intervalo /
Total de litros abastecidos após o abastecimento
completo inicial, incluindo o abastecimento final

Abastecimentos parciais intermediários deverão
integrar o cálculo.

O abastecimento completo inicial será utilizado
como referência e não deverá integrar o volume
consumido no intervalo.

### RN-ABA-003 — Custo médio do combustível

Custo médio por litro:

Valor total dos abastecimentos considerados /
Quantidade total de litros considerados

Os períodos e registros utilizados no cálculo
deverão permanecer identificáveis.

### RN-ABA-004 — Custo de combustível por quilômetro

Custo por quilômetro:

Custo médio por litro / Consumo médio em km/l

### RN-ABA-005 — Combustível consumido na jornada

Custo estimado:

Quilometragem profissional x Custo por quilômetro

Enquanto não houver histórico suficiente, utilizar
o consumo médio informado pelo motorista.

O resultado deverá ser identificado como estimado.

### RN-ABA-006 — Fluxo de caixa

O valor pago no abastecimento deverá integrar
o fluxo de caixa na data do pagamento.

O custo de combustível consumido deverá integrar
o resultado operacional da jornada.

Esses valores representam conceitos diferentes
e não deverão ser somados no mesmo resultado.

### RN-ABA-007 — Combustíveis diferentes

O sistema deverá identificar o combustível utilizado.

Intervalos com mistura de combustíveis deverão
ser identificados como consumo combinado.

Não atribuir rendimento individual a cada combustível
sem informações suficientes.

## 5. Manutenção

### RN-MAN-001 — Classificação

As manutenções deverão ser classificadas como:

- Preventivas.
- Corretivas.
- Inspeções.

### RN-MAN-002 — Manutenção por quilometragem

Próximo vencimento:

Hodômetro da última manutenção + Intervalo configurado

Quilometragem restante:

Hodômetro do próximo vencimento - Hodômetro atual

### RN-MAN-003 — Manutenção por data

Próximo vencimento:

Data da última manutenção + Intervalo configurado

### RN-MAN-004 — Vencimento combinado

Quando existirem critérios por data e quilometragem,
deverá prevalecer aquele que ocorrer primeiro.

### RN-MAN-005 — Estados da manutenção

- Em dia.
- Próxima do vencimento.
- Vencida.
- Inspeção necessária.
- Sem informações suficientes.

A antecedência dos alertas deverá ser configurável.

### RN-MAN-006 — Intervalos de manutenção

Os intervalos deverão ser configurados conforme:

- Manual do fabricante.
- Modelo e motorização do veículo.
- Condições de utilização.
- Histórico de manutenção.
- Orientação técnica especializada.

Não estabelecer intervalos universais para todos
os veículos.

### RN-MAN-007 — Componentes sujeitos a desgaste

Pneus, pastilhas, discos de freio, suspensão
e demais componentes sujeitos a desgaste
deverão possuir controle de inspeções.

O sistema não deverá afirmar o estado físico
de um componente exclusivamente pela quilometragem.

### RN-MAN-008 — Provisão de manutenção

Para componentes com custo e intervalo
de substituição estimáveis:

Provisão por quilômetro:

Custo estimado da manutenção / Vida útil estimada em km

Provisão da jornada:

Quilometragem profissional x Provisão por quilômetro

### RN-MAN-009 — Manutenção corretiva

Despesas emergenciais deverão integrar
o fluxo de caixa quando pagas.

Quando não estiverem cobertas por provisões
já apropriadas, deverão integrar também
o resultado econômico conforme sua natureza.

### RN-MAN-010 — Prevenção de duplicidades

Manutenções efetivamente realizadas e provisões
de manutenção deverão possuir tratamento distinto.

A parcela de uma manutenção já coberta por provisões
reconhecidas não deverá ser contabilizada novamente
como custo econômico.

Diferenças entre valores provisionados e realizados
deverão ser identificadas como ajustes.

A provisão calculada não representa necessariamente
dinheiro efetivamente reservado pelo motorista.

## 6. Depreciação patrimonial

### RN-DEP-001 — Depreciação

A depreciação representa a perda estimada
de valor econômico do veículo ao longo do tempo
e de sua utilização.

### RN-DEP-002 — Método inicial

Depreciação total estimada:

Valor de aquisição - Valor residual estimado

Depreciação por quilômetro:

Depreciação total estimada /
Quilometragem estimada durante o período de utilização

Depreciação da jornada:

Quilometragem profissional x Depreciação por quilômetro

### RN-DEP-003 — Limitações

A depreciação deverá ser identificada como estimativa.

O motorista poderá revisar suas premissas.

A depreciação acumulada deverá respeitar
o limite do valor depreciável do veículo.

A metodologia poderá evoluir futuramente
para modelos baseados em valores de mercado.

## 7. Custos fixos

### RN-CUS-001 — Classificação

Exemplos de custos fixos profissionais:

- Seguro.
- IPVA.
- Licenciamento.
- Assinaturas profissionais.
- Outras despesas recorrentes da atividade.

### RN-CUS-002 — Apropriação mensal

Despesas anuais:

Valor anual / 12

Despesas semestrais:

Valor semestral / 6

Despesas mensais:

Valor mensal

### RN-CUS-003 — Apropriação diária

Custo fixo diário planejado:

Custo fixo mensal /
Quantidade planejada de dias trabalhados

Esse valor será utilizado como estimativa
no diagnóstico diário.

O fechamento mensal deverá reconciliar os valores
apropriados com os custos efetivos do período.

### RN-CUS-004 — Utilização mista

Quando o veículo possuir utilização particular
e profissional, deverá ser possível configurar
o percentual de apropriação profissional dos custos.

## 8. Financiamentos

### RN-FIN-001 — Parcelas

Cada parcela poderá possuir:

- Valor total.
- Principal amortizado.
- Juros.
- Encargos.
- Data de vencimento.
- Situação do pagamento.

### RN-FIN-002 — Fluxo de caixa

O valor integral da parcela paga deverá
integrar o fluxo de caixa.

### RN-FIN-003 — Resultado econômico

A amortização do principal não deverá ser
tratada como despesa econômica.

Juros e encargos financeiros deverão ser
apropriados separadamente.

A parcela integral do financiamento não deverá
ser somada à depreciação como custo econômico.

### RN-FIN-004 — Informações incompletas

Quando não houver detalhamento dos componentes
da parcela, o sistema deverá indicar essa limitação.

O saldo devedor não deverá ser confundido
com a soma das parcelas futuras.

## 9. Resultados financeiros

### RN-RES-001 — Resultado de caixa

Resultado de caixa:

Recebimentos efetivos - Pagamentos efetivos

O cálculo deverá considerar as movimentações
financeiras efetivamente realizadas no período.

### RN-RES-002 — Resultado operacional

Resultado operacional:

Receita profissional
- Combustível consumido
- Despesas operacionais apropriadas
- Custos fixos profissionais apropriados

Não incluir despesas pessoais nesse indicador.

### RN-RES-003 — Resultado econômico

Resultado econômico estimado:

Resultado operacional
- Provisões de manutenção ainda não apropriadas
- Depreciação
- Juros e encargos financeiros apropriados
+/- Ajustes de manutenção

Os componentes deverão ser classificados
de maneira mutuamente exclusiva.

### RN-RES-004 — Margem econômica

Margem percentual:

Resultado econômico / Receita profissional x 100

### RN-RES-005 — Receita por quilômetro

Receita profissional / Quilometragem profissional

### RN-RES-006 — Custo por quilômetro

Custos econômicos profissionais /
Quilometragem profissional

### RN-RES-007 — Resultado por quilômetro

Resultado econômico / Quilometragem profissional

### RN-RES-008 — Receita por hora

Receita profissional / Horas efetivamente trabalhadas

### RN-RES-009 — Resultado por hora

Resultado econômico / Horas efetivamente trabalhadas

### RN-RES-010 — Divisão por zero

Indicadores com denominador igual a zero
deverão ser apresentados como indisponíveis.

Não apresentar resultados infinitos ou artificiais.

## 10. Planejamento financeiro

### RN-PLA-001 — Necessidade mensal de caixa

Considerar:

- Compromissos pessoais.
- Compromissos profissionais fixos.
- Parcelas de financiamentos.
- Reserva financeira desejada.
- Receitas complementares.

Cada compromisso deverá ser considerado uma única vez.

### RN-PLA-002 — Meta mensal

Meta de faturamento:

Necessidade mensal líquida /
(1 - Percentual estimado de custos variáveis)

O percentual deverá ser representado em formato decimal
e permanecer entre zero e um, sem incluir o valor um.

Custos fixos já incluídos na necessidade mensal
não deverão integrar novamente o percentual variável.

### RN-PLA-003 — Meta diária

Meta mensal restante /
Quantidade restante de dias planejados de trabalho

### RN-PLA-004 — Horas necessárias

Meta diária de faturamento /
Receita média por hora trabalhada

### RN-PLA-005 — Atualização de metas

As metas deverão ser recalculadas considerando:

- Receitas realizadas.
- Despesas realizadas.
- Compromissos futuros.
- Dias restantes de trabalho.
- Desempenho histórico.

### RN-PLA-006 — Limites de jornada

O sistema deverá informar quando uma meta
exigir uma jornada incompatível com os limites
configurados pelo motorista.

Não recomendar jornadas excessivas ou
desconsiderar períodos adequados de descanso.

## 11. Inteligência operacional

### RN-INT-001 — Diagnóstico

O diagnóstico deverá apresentar:

- Resultado financeiro.
- Resultado econômico.
- Comparação com as metas.
- Principais custos.
- Indicadores de eficiência.
- Alertas relevantes.
- Recomendações fundamentadas.

### RN-INT-002 — Melhores horários

As análises deverão considerar:

- Dia da semana.
- Faixa horária.
- Receita atribuível ao período.
- Tempo efetivamente trabalhado.
- Custos atribuíveis ao período, quando disponíveis.
- Quantidade de observações.

### RN-INT-003 — Média ponderada

Receita média por hora de determinada faixa:

Soma das receitas atribuídas à faixa /
Soma das horas trabalhadas na faixa

Não utilizar média simples dos indicadores diários
quando os períodos possuírem durações diferentes.

### RN-INT-004 — Rentabilidade por horário

Resultado econômico por hora:

Resultado econômico atribuível à faixa /
Horas trabalhadas na faixa

Quando não houver dados suficientes para atribuir
custos e receitas, apresentar análise parcial
ou explicitamente estimada.

### RN-INT-005 — Confiança estatística

O sistema deverá apresentar:

- Quantidade de observações.
- Período analisado.
- Tempo acumulado de trabalho.
- Disponibilidade dos dados.
- Limitações da análise.

Os critérios mínimos de confiança serão definidos
durante a homologação com dados reais.

### RN-INT-006 — Recomendações

As recomendações deverão ser baseadas em:

- Histórico do motorista.
- Evolução dos custos.
- Consumo de combustível.
- Rentabilidade.
- Cumprimento das metas.
- Histórico de manutenção.

Não apresentar relações de causa e efeito
sem evidências suficientes.

Não garantir faturamento futuro.

## 12. Importação de dados

### RN-IMP-001 — Origem

Todo registro importado deverá identificar:

- Plataforma de origem.
- Arquivo de origem.
- Data da importação.
- Período correspondente.
- Identificador externo, quando disponível.

### RN-IMP-002 — Idempotência

A importação repetida de um arquivo não deverá
duplicar receitas, corridas ou pagamentos.

### RN-IMP-003 — Correções

Ajustes posteriores deverão preservar
a rastreabilidade dos valores anteriores.

### RN-IMP-004 — Formato

Os contratos definitivos de importação serão definidos
após análise dos arquivos reais disponibilizados
pela Uber.

Não presumir a existência de campos ainda não validados.

## 13. Precisão e armazenamento

- Valores monetários deverão utilizar tipos decimais.
- Não utilizar FLOAT para cálculos monetários.
- Arredondar valores monetários na apresentação
  e nos limites contábeis definidos.
- Preservar precisão intermediária nos cálculos.
- Utilizar quilômetros como unidade de distância.
- Utilizar litros como unidade de combustível.
- Armazenar horários em UTC.
- Apresentar horários no fuso local do motorista.
- Identificar a origem das informações calculadas.
- Preservar a versão das regras utilizadas.

## 14. Segurança e isolamento

- Cada registro deverá pertencer ao assinante autorizado.
- O backend deverá validar o contexto institucional.
- Não confiar em identificadores enviados pelo cliente
  sem validação de propriedade.
- Administradores comerciais não deverão possuir
  acesso indiscriminado aos dados financeiros pessoais.
- Operações offline deverão preservar a propriedade
  dos registros durante a sincronização.
- Nenhuma credencial de plataformas de transporte
  deverá ser armazenada pelo VETTRO.

## 15. Critérios de evolução

As regras estabelecidas neste documento constituem
a especificação inicial do produto.

Alterações deverão ser documentadas e acompanhadas
por testes automatizados.

Os resultados deverão ser homologados com dados reais
antes da disponibilização comercial.

A metodologia financeira deverá ser revisada
durante a homologação, especialmente quanto à
apropriação de custos, provisões e depreciação.

O propósito do VETTRO não é substituir um sistema
contábil ou fiscal, mas fornecer informações
gerenciais para o motorista compreender e melhorar
a rentabilidade de sua atividade.


## Complemento - Governança comercial

### RN-COM-001 — Identidade institucional

Cada motorista deverá possuir uma identidade
institucional administrada pela Deja Platform.

Uma identidade existente poderá ser vinculada
ao VETTRO mediante autenticação e autorização.

Não criar identidades duplicadas.

A existência de uma conta institucional não
constitui autorização automática para utilizar
o VETTRO.

### RN-COM-002 — Ativação da conta

A ativação dependerá de:

- Confirmação do endereço de e-mail.
- Autorização de cadastramento.
- Provisionamento institucional.
- Vinculação ao produto.
- Concessão das permissões necessárias.
- Criação da licença.

O provisionamento deverá prevenir duplicidades
e inconsistências em caso de falhas.

### RN-COM-003 — Isolamento

Cada assinante deverá possuir um contexto
individual de propriedade dos dados.

A autenticação, autorização e licença deverão
ser verificadas pelo backend.

Não permitir acesso aos dados de outros
assinantes mediante manipulação de identificadores.

### RN-COM-004 — Período experimental

O período experimental inicial será
de 30 dias consecutivos.

A contagem deverá começar na ativação
da licença do VETTRO.

Durante esse período, o motorista terá acesso
integral às funcionalidades disponibilizadas.

O período experimental não poderá ser
reiniciado mediante:

- Reinstalação do aplicativo.
- Alteração da senha.
- Nova autenticação.
- Alteração da data do dispositivo.

Prorrogações administrativas deverão
possuir rastreabilidade.

### RN-COM-005 — Mensalidade

O valor inicial homologado da assinatura
mensal será R$ 14,90.

O valor deverá ser administrado
pela Deja Platform.

Alterações comerciais não deverão modificar
retroativamente cobranças já emitidas.

Os valores financeiros deverão utilizar
representação decimal de precisão adequada.

### RN-COM-006 — Período de tolerância

Após o encerramento do período experimental
ou vencimento da assinatura mensal,
conceder cinco dias consecutivos de tolerância.

Durante a tolerância:

- Manter o acesso operacional integral.
- Disponibilizar a cobrança PIX.
- Apresentar avisos de regularização.
- Apresentar contagem regressiva.
- Permitir continuidade da utilização.

O encerramento do aviso não deverá alterar
o prazo comercial.

### RN-COM-007 — Contagem regressiva

A contagem deverá ser determinada pelo servidor.

Sequência visual inicial:

5 dias restantes.
4 dias restantes.
3 dias restantes.
2 dias restantes.
1 dia restante.
Prazo encerrado.

O cálculo deverá utilizar a diferença entre
o instante atual e o prazo de regularização.

A quantidade apresentada deverá corresponder
ao arredondamento para cima dos dias restantes,
enquanto o prazo não estiver encerrado.

O sistema deverá apresentar também a data
e hora limite de regularização.

O último dia deverá possuir destaque visual.

A data do dispositivo não deverá constituir
referência definitiva para o licenciamento.

### RN-COM-008 — Continuidade da utilização

Durante o período de tolerância,
disponibilizar o botão:

Continuar utilizando mesmo assim

A utilização desse botão não deverá:

- Prorrogar o período de tolerância.
- Alterar a situação financeira.
- Reiniciar a contagem regressiva.
- Confirmar pagamentos.
- Impedir avisos posteriores.

Ao término do prazo, remover essa opção.

### RN-COM-009 — Suspensão comercial

Após o encerramento da tolerância,
sem pagamento confirmado ou autorização
administrativa válida, suspender a licença.

A suspensão deverá bloquear novas
operações profissionais.

A identidade institucional do usuário
deverá permanecer preservada.

A suspensão do VETTRO não deverá provocar
o bloqueio de outros produtos autorizados
da Deja Platform.

### RN-COM-010 — Preservação dos dados

A suspensão comercial não deverá provocar
exclusão dos dados do motorista.

O usuário deverá manter acesso restrito para:

- Consultar os próprios registros.
- Exportar os próprios dados.
- Consultar cobranças.
- Regularizar a assinatura.
- Gerenciar suas credenciais.

Jornadas em andamento deverão possuir
mecanismo seguro de encerramento.

Informações pendentes de sincronização
deverão ser preservadas.

### RN-COM-011 — Cortesias e prorrogações

Administradores autorizados poderão:

- Conceder licenças de cortesia.
- Prorrogar períodos experimentais.
- Prorrogar períodos de tolerância.
- Autorizar regularizações excepcionais.

Toda alteração deverá possuir:

- Identificação do responsável.
- Data e hora.
- Justificativa.
- Situação anterior.
- Nova situação.

### RN-COM-012 — Configuração institucional

Os parâmetros comerciais deverão permanecer
centralizados na Deja Platform.

Parâmetros iniciais:

- Mensalidade: R$ 14,90.
- Período experimental: 30 dias.
- Período de tolerância: 5 dias.
- Provedor financeiro: Mercado Pago.
- Modalidade: PIX dinâmico.

Não fixar esses parâmetros no frontend.


## Complemento - Pagamentos e licenciamento

### RN-PAG-001 — Provedor financeiro

O Mercado Pago será o primeiro provedor
financeiro institucional da Deja Platform.

A integração deverá ocorrer exclusivamente
por intermédio do backend institucional.

### RN-PAG-002 — Cobrança individual

Cada cobrança deverá possuir identificação
individual e rastreável.

A cobrança deverá estar vinculada
ao assinante, licença e período de referência.

Não emitir cobranças duplicadas
para a mesma obrigação financeira.

### RN-PAG-003 — Geração automática

A primeira cobrança deverá ser gerada
ao término do período experimental.

As cobranças seguintes deverão ser geradas
conforme os vencimentos mensais.

Uma cobrança válida deverá ser reutilizada
nos acessos posteriores.

A substituição de uma cobrança expirada
não deverá reiniciar o período de tolerância.

### RN-PAG-004 — PIX Copia e Cola

Disponibilizar o código PIX dinâmico
correspondente à cobrança do assinante.

O código deverá ser válido e representar
o valor efetivamente devido.

Não utilizar códigos ilustrativos em produção.

### RN-PAG-005 — Confirmação automática

O pagamento deverá ser confirmado mediante:

- Recebimento de notificação do provedor
  ou identificação por conciliação.
- Validação da autenticidade da notificação,
  quando aplicável.
- Consulta oficial do pagamento.
- Validação dos valores.
- Validação da moeda.
- Validação da conta recebedora.
- Correspondência com a cobrança.
- Prevenção de processamento duplicado.

O recebimento de uma notificação não
constitui isoladamente confirmação financeira.

### RN-PAG-006 — Idempotência financeira

Um pagamento confirmado não deverá
ser processado mais de uma vez.

Notificações duplicadas não deverão gerar:

- Receitas duplicadas.
- Renovações duplicadas.
- Prorrogações indevidas.
- Créditos comerciais indevidos.

### RN-PAG-007 — Conciliação

O sistema deverá consultar periodicamente
as cobranças pendentes junto ao provedor.

A conciliação deverá recuperar pagamentos
confirmados cujas notificações não tenham
sido recebidas ou processadas.

Falhas temporárias deverão permitir
novas tentativas controladas.

### RN-PAG-008 — Renovação

Após confirmação financeira válida,
renovar automaticamente a licença
pelo período contratado.

Pagamentos antecipados deverão preservar
os períodos de utilização já adquiridos.

Uma cobrança liquidada deverá produzir
somente uma renovação correspondente.

A política definitiva de datas mensais,
pagamentos durante a tolerância e pagamentos
após suspensão deverá ser formalizada
antes do lançamento comercial.

### RN-PAG-009 — Reativação

Após confirmação do pagamento correspondente,
reativar automaticamente a licença suspensa
por inadimplência.

Preservar integralmente os dados existentes.

Um pagamento não deverá remover bloqueios
administrativos ou de segurança independentes.

### RN-PAG-010 — Verificação solicitada pelo usuário

O botão:

Já realizei o pagamento

Deverá solicitar nova verificação financeira.

O acionamento do botão não poderá liberar
uma licença sem confirmação válida.

### RN-PAG-011 — Contingência administrativa

A confirmação manual deverá permanecer
como mecanismo de contingência.

O administrador deverá verificar o recebimento
antes de confirmar o pagamento.

Toda confirmação manual deverá possuir
justificativa e registro de auditoria.

O processamento posterior de uma notificação
automática não deverá duplicar a renovação.

### RN-PAG-012 — Informações financeiras

Distinguir:

- Valor bruto recebido.
- Tarifa do provedor financeiro.
- Valor líquido.
- Receita realizada.
- Receita recorrente estimada.
- Cobranças pendentes.
- Pagamentos devolvidos.

Não utilizar estimativas de tarifas como
valores financeiros efetivamente realizados.

### RN-PAG-013 — Divergências e devoluções

Pagamentos com valores divergentes,
duplicidades financeiras ou devoluções
deverão possuir tratamento rastreável.

Não aplicar automaticamente uma nova
renovação em razão de pagamento excedente.

A política definitiva de devoluções
e créditos comerciais deverá ser homologada
antes do lançamento.

### RN-PAG-014 — Licenciamento offline

A primeira autenticação dependerá
de conexão com o servidor.

A utilização offline deverá respeitar
uma autorização de validade limitada.

A expiração da licença não deverá causar
perda de informações locais.

O sistema deverá revalidar a autorização
quando recuperar a conexão.

A revogação imediata em dispositivos
desconectados não poderá ser garantida.

### RN-PAG-015 — Automação comercial

A operação comercial normal deverá
ocorrer sem intervenção administrativa.

A automação deverá contemplar:

- Emissão de cobranças.
- Confirmação de pagamentos.
- Conciliação.
- Renovação.
- Suspensão.
- Reativação.

A confirmação manual será contingencial.

A automação financeira constitui requisito
obrigatório para o lançamento comercial.

O PIX Automático recorrente permanecerá
como possibilidade de evolução futura.


## Complemento - Governança administrativa

### RN-GOV-001 — Menor privilégio

A administração deverá respeitar
permissões específicas por responsabilidade.

Administradores comerciais não deverão
possuir acesso indiscriminado aos dados
financeiros pessoais dos motoristas.

Nenhum administrador deverá conseguir
recuperar ou visualizar senhas de usuários.

### RN-GOV-002 — Auditoria

Registrar as operações relevantes relacionadas a:

- Usuários.
- Permissões.
- Licenças.
- Assinaturas.
- Cobranças.
- Pagamentos.
- Cortesias.
- Prorrogações.
- Suspensões.
- Reativações.
- Configurações comerciais.

Os registros deverão identificar
o responsável e as alterações realizadas.

### RN-GOV-003 — Separação comercial

As regras financeiras institucionais
deverão permanecer separadas das informações
financeiras profissionais dos motoristas.

A receita comercial da Deja Platform
não deverá integrar os indicadores
operacionais individuais do VETTRO.

### RN-GOV-004 — Documentos normativos

As especificações comerciais detalhadas
encontram-se nos documentos:

- access-and-commercial-governance.md
- payment-integration.md

A implementação deverá respeitar também:

- functional-requirements.md
- technical-architecture.md
- development-roadmap.md


## Histórico de revisão - Versão 1.1

Data: 07/12/2026.

Alterações:

- Identidade institucional.
- Autocadastro e ativação.
- Licenciamento por produto.
- Período experimental de 30 dias.
- Mensalidade inicial de R$ 14,90.
- Período de tolerância de cinco dias.
- Contagem regressiva.
- Suspensão comercial.
- Preservação dos dados.
- Mercado Pago.
- PIX dinâmico.
- Confirmação automática.
- Conciliação financeira.
- Idempotência.
- Renovação e reativação automáticas.
- Governança administrativa.
- Auditoria comercial.
- Regras de autorização offline.

Decisões comerciais homologadas em 07/12/2026.

VETTRO — Dirija. Controle. Evolua.

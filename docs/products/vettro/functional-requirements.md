# VETTRO — Requisitos Funcionais

## Status

Versão: 1.2
Data: 08/12/2026
Status: Especificação inicial

## 1. Dashboard

- Apresentar o veículo selecionado.
- Apresentar a fotografia do veículo quando disponível, conforme RF-VEI-004.
- Apresentar o último hodômetro registrado.
- Apresentar a meta financeira diária.
- Apresentar o resultado das últimas jornadas.
- Apresentar alertas de manutenção.
- Disponibilizar acesso rápido às operações principais.
- Identificar jornadas abertas e pendências de sincronização.

## 2. Jornadas

### RF-JOR-001 — Iniciar jornada

- Selecionar o veículo.
- Sugerir o último hodômetro registrado.
- Informar e confirmar o hodômetro inicial.
- Registrar automaticamente data e hora.
- Perguntar se houve abastecimento.
- Permitir apenas uma jornada ativa por motorista.

### RF-JOR-002 — Jornada ativa

- Apresentar o tempo decorrido.
- Permitir registro de abastecimentos.
- Permitir registro de despesas.
- Permitir registro de ocorrências.
- Permitir pausa e retomada.
- Preservar os registros quando o aplicativo for fechado.
- Permitir funcionamento sem conexão com a internet.
- Não exigir interação durante a condução do veículo.

### RF-JOR-003 — Ocorrências

Permitir o registro simplificado de:

- Abastecimento.
- Pedágio.
- Estacionamento.
- Alimentação.
- Lavagem.
- Pneu furado.
- Manutenção emergencial.
- Outras despesas.
- Observações.

### RF-JOR-004 — Encerrar jornada

- Informar o hodômetro final.
- Validar a consistência da quilometragem.
- Registrar automaticamente data e hora.
- Calcular distância total percorrida.
- Calcular duração total e tempo efetivo de trabalho.
- Apresentar despesas registradas.
- Permitir informar receitas manualmente.
- Permitir importar arquivos oficiais da plataforma de transporte.
- Permitir gerar o diagnóstico da jornada.
- Permitir complementar informações posteriormente.

### RF-JOR-005 — Histórico

- Consultar jornadas anteriores.
- Filtrar por período e veículo.
- Consultar detalhes de receitas e despesas.
- Identificar jornadas incompletas.
- Permitir correções com rastreabilidade.
- Recalcular resultados após correções.

## 3. Veículos

### RF-VEI-001 — Cadastro

- Marca.
- Modelo.
- Ano de fabricação.
- Ano do modelo.
- Motorização.
- Tipo de combustível.
- Placa opcional.
- Hodômetro atual.
- Data de aquisição.
- Valor de aquisição.
- Valor de mercado informado.
- Situação do financiamento.
- Consumo médio estimado.

### RF-VEI-002 — Gestão patrimonial

- Histórico de quilometragem.
- Quilometragem profissional.
- Quilometragem particular.
- Depreciação estimada.
- Histórico de custos.
- Seguro.
- IPVA.
- Licenciamento.
- Financiamento.
- Estimativa do custo total de propriedade.

### RF-VEI-003 — Gerenciamento

- Permitir múltiplos veículos.
- Identificar o veículo principal.
- Permitir inativar veículos.
- Preservar o histórico dos veículos inativados.

### RF-VEI-004 — Fotografia do veículo

- Permitir o cadastro opcional de uma fotografia principal do veículo.
- Permitir captura pela câmera ou seleção pela galeria.
- Validar o formato e o tamanho da imagem.
- Otimizar a imagem antes do armazenamento.
- Armazenar a fotografia de maneira segura.
- Vincular a fotografia ao respectivo veículo.
- Apresentar a miniatura no Dashboard.
- Permitir substituir ou excluir a fotografia.
- Utilizar o ícone padrão quando não houver fotografia.
- Garantir o isolamento das imagens entre assinantes.
- Disponibilizar a miniatura offline após sincronização.

A implementação ocorrerá durante o desenvolvimento
do módulo completo de Veículos.

Não utilizar imagens externas como dependência
obrigatória para a identificação do veículo.

## 4. Abastecimentos

### RF-ABA-001 — Registro

- Veículo.
- Data e hora.
- Hodômetro.
- Tipo de combustível.
- Quantidade de litros.
- Valor por litro.
- Valor total.
- Posto de combustível opcional.
- Identificação de tanque completo ou parcial.
- Comprovante opcional.

### RF-ABA-002 — Indicadores

- Consumo médio real.
- Histórico de consumo.
- Histórico de preços.
- Custo de combustível por quilômetro.
- Comparação entre períodos.
- Estimativa de combustível consumido por jornada.

O consumo real deverá ser calculado considerando
intervalos válidos entre abastecimentos completos,
incluindo abastecimentos parciais intermediários.

O valor abastecido não deverá ser confundido com
o custo de combustível consumido na jornada.

## 5. Manutenção

### RF-MAN-001 — Plano de manutenção

Permitir configurar manutenções por data,
quilometragem ou inspeção física.

Categorias iniciais:

- Óleo do motor.
- Filtro de óleo.
- Filtro de ar.
- Filtro de combustível.
- Filtro de cabine.
- Pneus.
- Pastilhas de freio.
- Discos de freio.
- Fluido de freio.
- Sistema de arrefecimento.
- Velas de ignição.
- Correias.
- Bateria.
- Suspensão.
- Alinhamento e balanceamento.
- Outras manutenções.

### RF-MAN-002 — Registro de manutenção

- Veículo.
- Categoria.
- Data.
- Hodômetro.
- Descrição do serviço.
- Peças substituídas.
- Valor de peças.
- Valor de mão de obra.
- Valor total.
- Prestador do serviço opcional.
- Comprovante opcional.
- Próxima manutenção prevista.

### RF-MAN-003 — Alertas

- Identificar manutenções próximas.
- Identificar manutenções vencidas.
- Apresentar quilometragem restante.
- Apresentar prazo restante.
- Permitir configurar antecedência dos alertas.
- Recomendar inspeções quando aplicável.

Os intervalos deverão respeitar o manual do veículo
e suas condições de utilização.

O sistema não deverá afirmar condições físicas
de componentes sem inspeção adequada.

## 6. Financeiro

### RF-FIN-001 — Despesas profissionais

- Registrar despesas fixas e variáveis.
- Classificar despesas por categoria.
- Vincular despesas ao veículo.
- Vincular despesas à jornada quando aplicável.
- Consultar histórico de despesas.
- Identificar despesas recorrentes.

### RF-FIN-002 — Compromissos pessoais

- Descrição.
- Categoria.
- Valor.
- Data de vencimento.
- Periodicidade.
- Situação do pagamento.
- Data prevista de encerramento.

### RF-FIN-003 — Financiamentos

- Valor financiado.
- Instituição financeira opcional.
- Quantidade de parcelas.
- Valor das parcelas.
- Datas de vencimento.
- Parcelas pagas.
- Parcelas restantes.
- Saldo devedor informado ou calculado quando possível.
- Previsão de encerramento.

### RF-FIN-004 — Planejamento

- Calcular necessidade mensal de renda.
- Considerar receitas complementares.
- Considerar compromissos profissionais e pessoais.
- Permitir definir reservas financeiras.
- Permitir simular cenários.
- Calcular metas mensais, semanais e diárias.
- Estimar horas de trabalho necessárias.
- Recalcular metas conforme resultados realizados.

Não haverá integração bancária ou Open Finance.

## 7. Importação de dados

### RF-IMP-001 — Importação

- Receber arquivos oficiais exportados pela Uber.
- Identificar o formato do arquivo.
- Validar o conteúdo.
- Normalizar valores, datas e horários.
- Identificar o período correspondente.
- Apresentar uma prévia da importação.
- Permitir confirmação pelo motorista.
- Identificar registros duplicados.
- Preservar a origem das informações.
- Permitir reprocessamento controlado.

A especificação definitiva dependerá da análise
dos arquivos reais disponibilizados pela Uber.

## 8. Inteligência operacional

### RF-INT-001 — Diagnóstico da jornada

Apresentar, mediante uma única ação:

- Receita da jornada.
- Despesas efetivamente pagas.
- Custo estimado do combustível consumido.
- Provisão para manutenção.
- Depreciação estimada.
- Custos fixos apropriados.
- Resultado de caixa.
- Resultado operacional.
- Resultado econômico estimado.
- Receita por quilômetro.
- Custo por quilômetro.
- Resultado por quilômetro.
- Receita por hora.
- Resultado por hora.
- Comparação com a meta diária.
- Recomendações de melhoria.

### RF-INT-002 — Melhores horários

- Analisar resultados por dia da semana.
- Analisar resultados por faixa horária.
- Considerar horas efetivamente trabalhadas.
- Considerar receitas e custos disponíveis.
- Apresentar mapa de rentabilidade por horário.
- Identificar períodos de maior produtividade.
- Identificar períodos de menor produtividade.
- Informar quantidade de observações utilizadas.
- Sinalizar quando os dados forem insuficientes.

### RF-INT-003 — Evolução profissional

- Comparar resultados diários.
- Comparar resultados semanais.
- Comparar resultados mensais.
- Identificar tendências de custos.
- Identificar tendências de consumo.
- Identificar tendências de rentabilidade.
- Apresentar recomendações fundamentadas.
- Acompanhar o cumprimento das metas.

As análises iniciais utilizarão estatística,
algoritmos e regras de negócio, sem dependência
de serviços pagos de inteligência artificial.

## 9. Requisitos transversais

- Interface prioritariamente móvel.
- Identidade visual conforme mockup aprovado.
- Instalação como PWA.
- Operações essenciais disponíveis offline.
- Sincronização segura após restabelecimento da conexão.
- Prevenção de duplicidades.
- Autenticação pela Deja Platform.
- Isolamento de dados entre assinantes.
- Proteção das informações pessoais e financeiras.
- Exportação dos dados do próprio motorista.
- Valores monetários em reais.
- Interface em português do Brasil.
- Tratamento explícito de dados ausentes e estimados.
- Rastreabilidade das alterações relevantes.
- Preservação da integridade das demais aplicações.

## 10. Princípios de negócio

A Uber gerencia as corridas.
O VETTRO gerencia a atividade profissional.

O VETTRO deverá diferenciar:

- Receita.
- Fluxo de caixa.
- Despesas efetivamente pagas.
- Custos operacionais.
- Provisões financeiras.
- Depreciação.
- Resultado econômico.

Nenhuma despesa deverá ser contabilizada duas vezes.

O objetivo do produto é permitir que o motorista
trabalhe com maior eficiência, preserve seu patrimônio
e compreenda a rentabilidade real de sua atividade.


## 11. Autenticação e gerenciamento de conta

### RF-AUT-001 — Autocadastro

- Permitir criar conta diretamente pelo VETTRO.
- Solicitar nome, e-mail e senha.
- Solicitar confirmação de senha.
- Apresentar os termos de utilização.
- Apresentar a política de privacidade.
- Realizar confirmação do endereço de e-mail.
- Impedir duplicação de identidades institucionais.
- Permitir vinculação segura de usuários existentes.
- Utilizar a autenticação central da Deja Platform.

### RF-AUT-002 — Ativação de conta

- Validar a confirmação do endereço de e-mail.
- Realizar provisionamento institucional.
- Criar ou identificar o tenant individual.
- Conceder permissões iniciais.
- Vincular o usuário ao VETTRO.
- Criar a licença de utilização.
- Ativar o período experimental.
- Registrar as operações para auditoria.

### RF-AUT-003 — Login

- Permitir autenticação por e-mail e senha.
- Permitir exibir ou ocultar a senha.
- Validar as credenciais pelo backend.
- Apresentar mensagens de erro.
- Consultar a situação da licença.
- Direcionar o usuário conforme sua autorização.
- Apresentar avisos comerciais quando aplicável.

Mensagem homologada para credenciais inválidas:

Credenciais inválidas. Você pode criar uma conta
ou clicar em "Esqueceu sua senha?".

### RF-AUT-004 — Recuperação de senha

- Permitir solicitar recuperação de senha.
- Utilizar mecanismos institucionais seguros.
- Enviar instruções de recuperação.
- Validar a identidade do solicitante.
- Permitir definição de nova senha.
- Informar a conclusão da operação.
- Não revelar a existência de contas.
- Não enviar senhas por e-mail.

### RF-AUT-005 — Gerenciamento da conta

- Consultar informações cadastrais.
- Alterar informações permitidas.
- Alterar senha.
- Consultar situação da assinatura.
- Consultar vencimentos.
- Exportar os próprios dados.
- Encerrar a sessão.

## 12. Assinaturas e licenciamento

### RF-LIC-001 — Período experimental

- Disponibilizar inicialmente 30 dias gratuitos.
- Iniciar a contagem na ativação da licença.
- Permitir acesso integral durante o período.
- Consultar a situação do período experimental.
- Controlar o prazo pelo backend.
- Permitir prorrogação administrativa.

### RF-LIC-002 — Período de tolerância

- Disponibilizar inicialmente cinco dias adicionais.
- Aplicar após o encerramento do período experimental.
- Aplicar aos vencimentos mensais.
- Manter acesso operacional durante a tolerância.
- Apresentar avisos comerciais.
- Informar os dias restantes.
- Disponibilizar pagamento via PIX.

### RF-LIC-003 — Aviso de regularização

Apresentar após o login ou reabertura do PWA:

- Logotipo oficial.
- Mensagem de encerramento do período gratuito.
- Mensagem de vencimento mensal, quando aplicável.
- Valor devido.
- Data e hora limite de regularização.
- Contagem regressiva.
- Barra indicadora do prazo restante.
- Código PIX Copia e Cola.
- Botão Copiar código PIX.
- Botão Continuar utilizando mesmo assim.

O valor inicial da assinatura será R$ 14,90.

Os valores e prazos deverão ser obtidos
a partir da configuração institucional.

### RF-LIC-004 — Contagem regressiva

Apresentar a evolução do prazo:

- 5 dias restantes.
- 4 dias restantes.
- 3 dias restantes.
- 2 dias restantes.
- 1 dia restante.
- Prazo encerrado.

Utilizar a barra indicadora e as cores
de advertência homologadas.

A contagem deverá utilizar informações
validadas pelo servidor.

### RF-LIC-005 — Suspensão comercial

Após o encerramento da tolerância,
sem pagamento confirmado:

- Suspender automaticamente a licença.
- Bloquear novas operações profissionais.
- Remover a opção de continuar utilizando.
- Apresentar a situação da assinatura.
- Disponibilizar pagamento.
- Permitir consultar os próprios registros.
- Permitir exportar os próprios dados.
- Preservar jornadas em andamento.
- Preservar informações pendentes de sincronização.

Não desabilitar globalmente a identidade
institucional do usuário.

### RF-LIC-006 — Renovação e reativação

- Renovar automaticamente após confirmação financeira.
- Atualizar a data do próximo vencimento.
- Reativar licenças suspensas por inadimplência.
- Remover avisos comerciais regularizados.
- Preservar os dados existentes.
- Respeitar bloqueios administrativos independentes.

## 13. Pagamentos

### RF-PAG-001 — Integração financeira

Utilizar o Mercado Pago como provedor inicial,
por intermédio da Deja Platform.

A modalidade inicial será PIX dinâmico.

O VETTRO não deverá acessar diretamente
os serviços financeiros autenticados do provedor.

### RF-PAG-002 — Geração de cobrança

- Gerar cobranças automaticamente.
- Identificar individualmente cada cobrança.
- Vincular a cobrança ao assinante.
- Vincular a cobrança ao período de referência.
- Disponibilizar código PIX Copia e Cola.
- Reutilizar cobranças válidas.
- Evitar cobranças duplicadas.
- Tratar cobranças expiradas.

### RF-PAG-003 — Pagamento

- Apresentar o valor devido.
- Apresentar o código PIX.
- Permitir copiar o código.
- Confirmar a cópia bem-sucedida.
- Disponibilizar alternativa de cópia manual.
- Apresentar a situação do pagamento.
- Permitir solicitar nova verificação.

### RF-PAG-004 — Confirmação automática

- Receber notificações do provedor.
- Validar a autenticidade das notificações.
- Consultar a situação oficial do pagamento.
- Validar valores e identificadores.
- Confirmar pagamentos automaticamente.
- Prevenir processamento duplicado.
- Atualizar a assinatura.
- Renovar ou reativar a licença.
- Registrar operações para auditoria.

### RF-PAG-005 — Conciliação financeira

- Consultar periodicamente cobranças pendentes.
- Recuperar notificações não recebidas.
- Identificar divergências financeiras.
- Atualizar pagamentos confirmados.
- Tratar falhas temporárias.
- Permitir reprocessamento autorizado.

### RF-PAG-006 — Contingência administrativa

- Permitir consultar falhas financeiras.
- Permitir solicitar nova conciliação.
- Permitir confirmar pagamentos verificados.
- Exigir autorização administrativa.
- Registrar justificativas.
- Preservar o histórico das operações.

A confirmação administrativa manual deverá
ser utilizada como contingência, não como
fluxo principal de confirmação financeira.

## 14. Governança administrativa

### RF-GOV-001 — Gerenciamento de assinantes

Disponibilizar na Deja Platform:

- Consulta de assinantes.
- Consulta de informações cadastrais necessárias.
- Data de cadastro.
- Data de ativação.
- Último acesso.
- Situação da licença.
- Situação da assinatura.
- Ativação administrativa.
- Suspensão administrativa.
- Bloqueio e desbloqueio.
- Revogação de sessões.
- Concessão de cortesias.
- Prorrogação de períodos experimentais.
- Histórico administrativo.

### RF-GOV-002 — Configuração comercial

Permitir configurar:

- Valor da mensalidade.
- Duração do período experimental.
- Duração do período de tolerância.
- Disponibilidade do autocadastro.
- Necessidade de aprovação administrativa.
- Parâmetros financeiros.
- Políticas de cortesia.
- Prorrogações autorizadas.

Os parâmetros comerciais não deverão
permanecer fixos no código do frontend.

### RF-GOV-003 — Gerenciamento financeiro

- Consultar cobranças.
- Consultar pagamentos.
- Consultar assinaturas.
- Consultar vencimentos.
- Consultar pagamentos pendentes.
- Consultar tarifas financeiras.
- Consultar receita bruta.
- Consultar receita líquida.
- Consultar devoluções.
- Consultar falhas de integração.
- Consultar histórico de conciliação.
- Executar operações de contingência autorizadas.

### RF-GOV-004 — Dashboard administrativo

Indicadores iniciais:

- Total de usuários cadastrados.
- Usuários aguardando ativação.
- Usuários em período experimental.
- Usuários em período de tolerância.
- Assinantes ativos.
- Assinaturas suspensas.
- Usuários bloqueados.
- Assinaturas canceladas.
- Licenças de cortesia.
- Novos cadastros por período.
- Pagamentos confirmados.
- Pagamentos pendentes.
- Receita bruta realizada.
- Tarifas financeiras.
- Receita líquida.
- Receita recorrente estimada.
- Taxa de conversão do período experimental.

Diferenciar receitas efetivamente recebidas
de projeções comerciais.

### RF-GOV-005 — Auditoria administrativa

- Registrar alterações de permissões.
- Registrar alterações de licenças.
- Registrar alterações comerciais.
- Registrar confirmações financeiras.
- Registrar intervenções administrativas.
- Identificar responsáveis pelas operações.
- Consultar histórico autorizado.

### RF-GOV-006 — Privacidade administrativa

- Aplicar o princípio do menor privilégio.
- Proteger informações cadastrais.
- Impedir acesso às senhas dos usuários.
- Impedir acesso administrativo indiscriminado
  aos dados financeiros pessoais dos motoristas.
- Restringir operações financeiras sensíveis.

## 15. Requisitos de lançamento comercial

A disponibilização comercial do VETTRO dependerá de:

- Autocadastro homologado.
- Autenticação homologada.
- Isolamento entre assinantes homologado.
- Licenciamento homologado.
- Governança administrativa homologada.
- Integração Mercado Pago homologada.
- Geração automática de cobranças.
- Confirmação automática de pagamentos.
- Conciliação financeira.
- Renovação automática.
- Suspensão automática.
- Reativação automática.
- Proteção dos dados.
- Testes de segurança.
- Testes de regressão.
- Homologação financeira.
- Aprovação expressa para publicação.

O fluxo comercial normal não deverá depender
de intervenção administrativa manual.

O PIX Automático recorrente permanece como
possibilidade de evolução futura.

## 16. Documentos normativos complementares

- access-and-commercial-governance.md
- payment-integration.md
- technical-architecture.md
- business-rules.md
- development-roadmap.md

## 17. Histórico de revisão

### Versão 1.1

Data: 07/12/2026.

Alterações:

- Requisitos de autocadastro.
- Ativação automatizada.
- Recuperação de senha.
- Gerenciamento de conta.
- Licenciamento comercial.
- Período experimental de 30 dias.
- Período de tolerância de cinco dias.
- Mensalidade inicial de R$ 14,90.
- Contagem regressiva.
- Integração com Mercado Pago.
- Pagamentos PIX dinâmicos.
- Confirmação financeira automática.
- Conciliação financeira.
- Renovação e reativação automáticas.
- Governança administrativa.
- Requisitos de lançamento comercial.

Decisões comerciais homologadas em 07/12/2026.


### Versão 1.2

Data: 08/12/2026.

Alterações:

- Inclusão do requisito RF-VEI-004.
- Cadastro opcional da fotografia principal do veículo.
- Captura pela câmera ou seleção pela galeria.
- Otimização e armazenamento seguro das imagens.
- Exibição da fotografia no Dashboard.
- Utilização do ícone padrão como alternativa.
- Isolamento das imagens entre assinantes.
- Disponibilidade offline da miniatura.

Requisitos homologados em 08/12/2026.

Implementação prevista para o módulo completo de Veículos.

VETTRO — Dirija. Controle. Evolua.

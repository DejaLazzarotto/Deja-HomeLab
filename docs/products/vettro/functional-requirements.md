# VETTRO — Requisitos Funcionais

## Status

Versão: 1.0
Data: 06/12/2026
Status: Especificação inicial

## 1. Dashboard

- Apresentar o veículo selecionado.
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

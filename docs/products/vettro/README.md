# VETTRO

**Dirija. Controle. Evolua.**

## Visão do produto

O VETTRO é um produto comercial independente da Deja Platform,
destinado à gestão financeira, operacional e patrimonial
de motoristas de aplicativos.

A Uber gerencia o transporte.
O VETTRO gerencia a atividade profissional.

## Objetivo

Transformar os dados das jornadas de trabalho em informações
confiáveis sobre custos, rentabilidade, manutenção do veículo
e planejamento financeiro.

## Módulos funcionais

- Dashboard
- Jornadas
- Veículos
- Abastecimentos
- Manutenção
- Financeiro
- Inteligência operacional

## Princípios fundamentais

- Simplicidade de utilização.
- Mínima necessidade de digitação.
- Segurança e privacidade.
- Funcionamento offline.
- Isolamento dos dados entre assinantes.
- Independência das plataformas de transporte.
- Diagnóstico financeiro ao final da jornada.
- Preservação do patrimônio do motorista.
- Recomendações baseadas em dados reais.
- Baixo custo operacional.

## Fora do escopo inicial

- Integração direta com a Uber Driver API.
- Captura de notificações de outros aplicativos.
- Leitura de telas de aplicativos de transporte.
- Aceitação ou recusa automática de corridas.
- Análise de ofertas em tempo real.
- Rastreamento GPS obrigatório.
- Integração bancária e Open Finance.

## Arquitetura tecnológica

- Angular
- Progressive Web App (PWA)
- IndexedDB
- Python
- FastAPI
- SQLAlchemy
- Alembic
- MySQL
- NGINX
- Ubuntu Server
- Contabo

O produto deverá reutilizar os componentes institucionais
existentes da Deja Platform, preservando a independência
de suas regras de negócio.

## Identidade do produto

- Nome: VETTRO
- Slogan: Dirija. Controle. Evolua.
- Idioma: Português do Brasil
- Moeda: BRL
- Identidade visual: verde, branco e grafite
- Modelo comercial: SaaS por assinatura
- Endereço: https://app.deja.com.br/vettro/
- API: https://app.deja.com.br/api/vettro/

## Governança

- Desenvolvimento em branch específica.
- Testes automatizados obrigatórios.
- Homologação antes da publicação.
- Preservação das demais aplicações da Deja Platform.
- Aprovação explícita para publicação em produção.
- Documentação permanente das decisões arquiteturais.

## Status

Em desenvolvimento inicial.

Data de início: 06/12/2026.


## Modelo comercial homologado

Decisões aprovadas em 07/12/2026:

- Modelo comercial: SaaS por assinatura mensal.
- Mensalidade inicial: R$ 14,90.
- Período experimental: 30 dias.
- Período de tolerância: 5 dias.
- Contagem regressiva para regularização.
- Autocadastro diretamente pelo VETTRO.
- Confirmação de e-mail.
- Ativação automatizada.
- Isolamento individual dos assinantes.
- Governança centralizada na Deja Platform.
- Provedor financeiro inicial: Mercado Pago.
- Modalidade inicial: PIX dinâmico.
- PIX Copia e Cola.
- Geração automática de cobranças.
- Confirmação automática de pagamentos.
- Conciliação financeira automática.
- Renovação automática das licenças.
- Suspensão automática por inadimplência.
- Reativação automática após confirmação financeira.
- Confirmação manual como contingência.
- Preservação dos dados dos motoristas.

Os parâmetros comerciais deverão ser configuráveis
pela administração da Deja Platform.

A automação financeira constitui requisito
obrigatório para o lançamento comercial.

O PIX Automático recorrente permanece como
possibilidade de evolução futura.

## Documentação oficial

- [Requisitos funcionais](functional-requirements.md)
- [Regras de negócio](business-rules.md)
- [Arquitetura técnica](technical-architecture.md)
- [Roteiro de desenvolvimento](development-roadmap.md)
- [Governança de acesso e comercialização](access-and-commercial-governance.md)
- [Integração financeira e pagamentos](payment-integration.md)

## Documentação prevista

- Modelo de dados: database-model.md.
- Segurança e privacidade: security-and-privacy.md.

Esses documentos deverão ser elaborados durante
as respectivas fases de desenvolvimento.

VETTRO — Dirija. Controle. Evolua.

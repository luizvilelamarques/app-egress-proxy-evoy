# PoC: Governança e Resiliência de Saída com Envoy Proxy (RUPE ↔ SICC)

## 📌 Contexto de Negócio (TJMG)
Esta Prova de Conceito (PoC) aborda o problema de **Efeito Cascata** em integrações críticas do TJMG. 
No cenário atual, quando o **SICC (On-Premise)** apresenta lentidão, o **RUPE (OCI)** esgota seu pool de threads do JBoss, causando indisponibilidade total do sistema, mesmo para funcionalidades que não dependem do SICC.

A solução proposta utiliza o **Envoy Proxy** como um *Egress Sidecar* para implementar governança e blindagem de recursos.

## 🏗️ Arquitetura da PoC
A infraestrutura é composta por três containers Docker:

1.  **Sistema A (RUPE):** Aplicação PHP 8.2-CLI simulando o JBoss.
2.  **Envoy Sidecar:** Proxy de governança interceptando o tráfego de saída.
3.  **Sistema B (SICC):** API simulada com comportamento instável (latência e falhas).



## 🛠️ Tecnologias
- **Envoy Proxy v1.28**
- **Docker & Docker Compose**
- **PHP 8.2** (Sistema de Origem e Destino)
- **Python 3** (Script de Stress Test)

## 🚀 Como Executar

### 1. Requisitos
- Docker e Docker Compose instalados.
- Python 3 instalado (para o script de estresse).

### 2. Subir o ambiente
```bash
docker-compose up -d
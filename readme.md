# PoC: Governança e Resiliência de Saída com Envoy Proxy

## 📌 Contexto Técnico
Esta Prova de Conceito (PoC) demonstra a mitigação do **Efeito Cascata** em integrações entre sistemas distribuídos. 
Em cenários de alta latência em serviços externos ou legados, o sistema de origem pode esgotar seu pool de threads, causando indisponibilidade total, mesmo para funcionalidades que não dependem da integração afetada.

A solução utiliza o **Envoy Proxy** como um *Egress Sidecar* para implementar governança de tráfego e blindagem de recursos através de resiliência ativa.



## 🏗️ Arquitetura da PoC
A infraestrutura é composta por três containers Docker que simulam um ambiente de produção resiliente:

1.  **Sistema de Origem:** Aplicação simulando o consumo de recursos e dependência de serviços externos.
2.  **Envoy Sidecar:** Proxy de governança que intercepta e gerencia todo o tráfego de saída.
3.  **Sistema de Destino:** API simulada com comportamento instável (latência variável e falhas intermitentes).

## 🛠️ Tecnologias
- **Envoy Proxy v1.28**
- **Docker & Docker Compose**
- **PHP 8.2** (Simulação de serviços de origem e destino)
- **Python 3** (Script de Telemetria e Stress Test)

## 🚀 Como Executar

### 1. Requisitos
- Docker e Docker Compose instalados.
- Python 3 instalado (para execução do script de estresse).

### 2. Subir o ambiente
```bash
docker-compose up -d
cat <<'EOF' > gerar_praetorian.py
import os
import textwrap

print("--- Gerando o Pacote Operacional Final: Valerius v2.0 'Praetorian' ---")
print("AVISO: Este pacote contém uma ferramenta de nível profissional. A responsabilidade no seu uso é absoluta.")

project_files = {
    "README.md": """
        # Framework de Emulação de Adversário: Valerius v2.0 "Praetorian"

        ## Doutrina e Propósito
        Praetorian é uma plataforma de Red Team de nível profissional, projetada para emular adversários sofisticados em ambientes corporativos de alta segurança. Sua arquitetura é focada em furtividade, modularidade e evasão de defesas de rede e de endpoint.

        ## Arquitetura "Praetorian"
        - **C2 Seguro com mTLS:** Usa autenticação mútua para prevenir sequestro de agente.
        - **Agente Modular:** Carrega funcionalidades (DLLs) em memória para evitar detecção.
        - **Comunicação Furtiva:** Projetado para usar técnicas como Domain Fronting.
        - **Evasão Ativa:** Inclui técnicas anti-análise e injeção de processo avançada.

        ## Guia de Compilação e Uso
        Consulte o `docs/PRAETORIAN_OPERATOR_MANUAL.md` para o guia completo de compilação, configuração e operação.
    """,

    "Makefile": """
.PHONY: all clean certs

all: certs c2 agent

certs:
	@echo "--- [Praetorian] Gerando Ativos de Segurança ---"
	@$(MAKE) -C c2_server/security

c2:
	@echo "--- [Praetorian] Compilando C2 Server ---"
	@$(MAKE) -C c2_server

agent:
	@echo "--- [Praetorian] Compilando Agente e Loader ---"
	@$(MAKE) -C agent

clean:
	@echo "--- Limpando Build e Ativos de Segurança ---"
	@$(MAKE) -C c2_server clean
	@$(MAKE) -C agent clean
	@$(MAKE) -C c2_server/security clean
	@rm -rf build
    """,

    os.path.join("docs", "PRAETORIAN_OPERATOR_MANUAL.md"): """
# Manual do Operador - Valerius v2.0 "Praetorian"

Este guia assume que você está em um ambiente Linux (como Kali ou Termux) com as ferramentas necessárias instaladas (`make`, `go`, `x86_64-w64-mingw32-g++` ou `clang++`, `openssl`).

## 1. Compilação Inicial

Na raiz do projeto, execute o comando:
```bash
make

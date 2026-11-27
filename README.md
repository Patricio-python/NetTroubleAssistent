# NetHelper — Diagnóstico de Rede

**NetHelper** (`NetTroubleAssistent`) é uma aplicação desktop multiplataforma (Windows e Linux) desenvolvida em Python com PyQt5 para executar comandos essenciais de diagnóstico e análise de conectividade de rede por meio de uma interface gráfica simples e moderna.

---

## 📋 Funcionalidades

A interface divide os testes em duas categorias principais:

### 1. Diagnóstico Local (Sem necessidade de destino)
* **IPConfig**: Exibe as configurações de rede dos adaptadores locais (`ipconfig` no Windows / Linux).
* **ARP**: Mostra a tabela de resolução de endereços ARP do dispositivo (`arp -a`).
* **NetStat**: Lista conexões de rede ativas, portas em escuta e os respectivos IDs de processo/PID (`netstat -ano` no Windows / `ss -anp` no Linux).
* **Route Print**: Exibe a tabela de roteamento IP local (`route print` no Windows / `route` no Linux).

### 2. Testes de Destino Remoto (Requer IP ou Domínio)
* **Ping**: Testa a conectividade e a latência até um host ou site informado (`ping`).
* **Tracert**: Rastreia a rota dos pacotes até o destino, exibindo os roteadores intermediários (`tracert` no Windows / `traceroute` no Linux).
* **NsLookup**: Consulta servidores DNS para obter registros e endereços IP de um domínio (`nslookup`).

---

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **PyQt5** (`5.15.11`) para a interface gráfica
* **Qt Designer** (`main.ui`) para estilização e layout da janela
* **Subprocess & OS** (bibliotecas padrão do Python) para detecção do sistema operacional e execução dos comandos de terminal

---

## 📁 Estrutura do Projeto

```text
├── main.py             # Código principal e lógica de execução dos comandos
├── main.ui             # Arquivo de interface gerado no Qt Designer
└── requirements.txt    # Dependências do projeto
```

---

## 🚀 Como Instalar e Executar

### Pré-requisitos
* Python 3 instalado no sistema.
* No **Linux**, certifique-se de ter os pacotes de rede instalados (como `net-tools`, `iproute2`, `traceroute` e `dnsutils`), pois algumas distribuições não os trazem por padrão.

### Passo a passo

1. **Clone este repositório e acesse a pasta do projeto:**
   ```bash
   git clone https://github.com
   cd NetTroubleAssistent
   ```

2. **(Opcional) Crie e ative um ambiente virtual:**
   ```bash
   python -m venv venv
   # No Windows:
   venv\Scripts\activate
   # No Linux:
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute a aplicação:**
   ```bash
   python main.py
   ```

---

## 💡 Como Usar

1. Para verificar informações da sua própria máquina, clique diretamente em qualquer botão da seção **Diagnóstico Local** (`IPConfig`, `ARP`, `NetStat` ou `Route Print`).
2. Para testar um destino externo, digite um endereço IP (ex.: `8.8.8.8`) ou domínio (ex.: `google.com`) no campo **IP / Domínio** e clique em `Ping`, `Tracert` ou `NsLookup`.
3. Acompanhe a saída no painel **Saída do Console**. 

> **Nota:** Ao utilizar `Ping` e `Tracert`, aguarde alguns instantes enquanto o programa testa e reúne todas as informações. Diferente do terminal tradicional (que exibe cada linha em tempo real), o resultado completo é exibido de uma só vez após a conclusão do comando.

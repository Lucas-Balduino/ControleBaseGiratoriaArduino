# 📸 Mesa Giratória para Escaneamento 3D (Arduino + Python)

Este projeto consiste em um sistema de automação de baixo custo para uma mesa giratória voltada para fotogrametria e escaneamento 3D. O ecossistema é composto por um firmware que roda em um **Arduino Nano** para o controle físico do motor de passo e uma interface gráfica (GUI) desenvolvida em **Python** para enviar comandos em tempo real de forma simples e intuitiva.

O grande diferencial deste projeto é o suporte nativo a **sistemas com redução mecânica por engrenagens** e uma lógica de **interrupção assíncrona** que permite abortar o movimento do motor a qualquer momento com segurança.

---

## 🚀 Funcionalidades

* **Controle Angular Calibrado:** Os ângulos digitados na interface equivalem ao movimento real da base giratória grande, e não ao eixo interno do motor, graças à compensação de redução de 6:1 no código.
* **Ajuste de Velocidade Dinâmico:** Slider integrado na interface para controlar a velocidade de rotação do motor entre 1 e 15 RPM.
* **Botão Abortar (Parada de Emergência):** Interrompe o giro instantaneamente no meio do processo caso algo saia do alinhamento.
* **Eficiência Térmica:** O firmware desliga a alimentação das bobinas do motor assim que o movimento termina, evitando superaquecimento.

---

## 🛠️ Hardware Necessário

* 1x Arduino Nano (ou Uno)
* 1x Motor de Passo 28BYJ-48 (5V)
* 1x Placa Driver ULN2003
* Estrutura de mesa giratória com **redução mecânica de 6:1** (Engrenagem do motor: 10 dentes / Engrenagem da base: 60 dentes)
* Cabo USB correspondente ao seu Arduino

### Esquema de Ligação (Pinout)

| Placa Driver (ULN2003) | Arduino Nano | Função |
| :---: | :---: | :--- |
| **IN1** | **D2** | Controle de Fase A |
| **IN2** | **D3** | Controle de Fase B |
| **IN3** | **D4** | Controle de Fase C |
| **IN4** | **D5** | Controle de Fase D |
| **- (GND)** | **GND** | Terra Comum |
| **+ (5-12V)** | **5V** | Alimentação Lógica/Potência |

> ⚠️ **Aviso de Corrente:** Para girar a base com objetos pesados, recomenda-se fortemente alimentar o Driver ULN2003 com uma fonte externa de 5V (conectando o GND da fonte externa ao GND do Arduino).

---

## 💻 Configuração do Software

### 1. Firmware do Arduino
1. Abra o arquivo `firmware.ino` (disponível neste repositório) no **Arduino IDE**.
2. Conecte seu Arduino Nano ao computador.
3. Em *Ferramentas > Placa*, selecione **Arduino Nano**.
4. *(Se necessário)* Em *Ferramentas > Processador*, mude para **ATmega328P (Old Bootloader)**.
5. Selecione a porta COM correta e clique em **Carregar (Upload)**.
6. **Feche o Monitor Serial do Arduino IDE** antes de abrir a interface Python.

### 2. Interface Python
Certifique-se de ter o Python 3 instalado no computador. Instale a biblioteca necessária para a comunicação serial rodando o seguinte comando no terminal:

```bash
pip install pyserial

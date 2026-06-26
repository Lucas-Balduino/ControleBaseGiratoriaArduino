#include <Stepper.h>

const int passosPorRevolucao = 2048;
Stepper meuMotor(passosPorRevolucao, 2, 4, 3, 5);
const float relacaoReducao = 6.0;

// Função auxiliar para desligar a energia das bobinas do motor
void desligarMotor() {
  digitalWrite(2, LOW);
  digitalWrite(3, LOW);
  digitalWrite(4, LOW);
  digitalWrite(5, LOW);
}

void setup() {
  Serial.begin(9600);
  meuMotor.setSpeed(6);
  desligarMotor(); 
}

void loop() {
  if (Serial.available() > 0) {
    String comando = Serial.readStringUntil('\n');
    comando.trim();
    
    // Se receber um comando de abortar isolado (garantia de segurança)
    if (comando == "ABORT") {
      desligarMotor();
      return;
    }

    int indiceVirgula = comando.indexOf(',');
    if (indiceVirgula != -1) {
      float anguloBase = comando.substring(0, indiceVirgula).toFloat();
      float rpmMotor = comando.substring(indiceVirgula + 1).toFloat();
      
      if (rpmMotor > 0) meuMotor.setSpeed(rpmMotor);
      
      // Calcula o total de passos necessários
      long passosTotais = round(anguloBase * ((passosPorRevolucao * relacaoReducao) / 360.0));
      
      long passosRestantes = abs(passosTotais);
      int direcao = (passosTotais > 0) ? 1 : -1;
      bool foiAbortado = false;

      // Executa o movimento em pequenos pedaços monitorando o Serial
      while (passosRestantes > 0) {
        if (Serial.available() > 0) {
          String interrupcao = Serial.readStringUntil('\n');
          interrupcao.trim();
          if (interrupcao == "ABORT") {
            foiAbortado = true;
            break; // Sai do loop de movimento imediatamente
          }
        }

        // Avança no máximo 10 passos por vez para manter a sensibilidade do botão
        int bloco = (passosRestantes > 10) ? 10 : passosRestantes;
        meuMotor.step(bloco * direcao);
        passosRestantes -= bloco;
      }
      
      desligarMotor(); // Garante o desligamento do motor pós-giro ou aborto
      
      if (foiAbortado) {
        Serial.println("ABORTADO");
      } else {
        Serial.println("FIM");
      }
    }
  }
}

import tkinter as tk
from tkinter import messagebox, ttk
import serial
import serial.tools.list_ports
import threading

conexao_arduino = None

def enviar_comando(angulo):
    global conexao_arduino
    if not conexao_arduino or not conexao_arduino.is_open:
        messagebox.showerror("Erro", "Conecte o Arduino primeiro!")
        return

    velocidade = slider_rpm.get()

    def processo():
        # Alterna o estado dos botões para evitar duplo clique acidental
        configurar_botoes("disabled")
        lbl_status.config(text="Base em movimento...", fg="blue")
        try:
            msg = f"{angulo},{velocidade}\n"
            conexao_arduino.write(msg.encode())
            
            while True:
                resposta = conexao_arduino.readline().decode().strip()
                if "FIM" in resposta or "ABORTADO" in resposta: 
                    break
            
            if "ABORTADO" in resposta:
                lbl_status.config(text="Giro abortado pelo usuário!", fg="red")
            else:
                lbl_status.config(text="Movimento concluído com sucesso!", fg="green")
        except:
            lbl_status.config(text="Falha crítica na comunicação Serial", fg="red")
        finally:
            configurar_botoes("normal")

    threading.Thread(target=processo, daemon=True).start()

def abortar_giro_imediato():
    global conexao_arduino
    if not conexao_arduino or not conexao_arduino.is_open:
        return
    try:
        # Envia a string de interrupção imediata
        conexao_arduino.write("ABORT\n".encode())
        lbl_status.config(text="Enviando comando de parada...", fg="darkred")
    except Exception as e:
        messagebox.showerror("Erro", f"Não foi possível enviar comando de parada: {e}")

def configurar_botoes(estado):
    btn_girar.config(state=estado)
    btn_360.config(state=estado)

# --- Criação da Interface Gráfica ---
root = tk.Tk()
root.title("Controle Scanner 3D - v2.5")
root.geometry("400x480")
root.resizable(False, False)

# 1. Painel de Conexão
frame_serial = tk.LabelFrame(root, text=" 1. Conexão Serial ", padx=5, pady=5)
frame_serial.pack(fill="x", padx=10, pady=5)

combo_portas = ttk.Combobox(frame_serial, values=[p.device for p in serial.tools.list_ports.comports()], state="readonly")
combo_portas.pack(side="left", padx=5, expand=True, fill="x")

def conectar():
    global conexao_arduino
    try:
        conexao_arduino = serial.Serial(combo_portas.get(), 9600, timeout=1)
        btn_conectar.config(state="disabled", text="Conectado", bg="green", fg="white")
        lbl_status.config(text="Pronto para operar", fg="green")
    except:
        messagebox.showerror("Erro", "Falha ao abrir a porta selecionada.")

btn_conectar = tk.Button(frame_serial, text="Conectar", command=conectar)
btn_conectar.pack(side="left", padx=5)

# 2. Painel de Velocidade
frame_vel = tk.LabelFrame(root, text=" 2. Velocidade da Base (RPM do Motor) ", padx=5, pady=5)
frame_vel.pack(fill="x", padx=10, pady=5)
slider_rpm = tk.Scale(frame_vel, from_=1, to=15, orient="horizontal")
slider_rpm.set(7)
slider_rpm.pack(fill="x", padx=10)

# 3. Painel de Comando Angular
frame_ang = tk.LabelFrame(root, text=" 3. Ângulo de Destino (Graus da Base) ", padx=5, pady=5)
frame_ang.pack(fill="x", padx=10, pady=5)

entry_ang = tk.Entry(frame_ang, font=("Arial", 12))
entry_ang.insert(0, "360")
entry_ang.pack(side="left", padx=10, pady=10, expand=True, fill="x")

btn_girar = tk.Button(frame_ang, text="Girar", width=10, command=lambda: enviar_comando(entry_ang.get()))
btn_girar.pack(side="left", padx=5)

# 4. Botões de Execução Rápida e Emergência
btn_360 = tk.Button(root, text="Girar 1 Volta Completa (360°)", bg="lightgray", command=lambda: enviar_comando(360))
btn_360.pack(fill="x", padx=10, pady=5)

# O Botão Abortar fica sempre ativo e funcional
btn_abortar = tk.Button(root, text="🛑 ABORTAR GIRO IMEDIATAMENTE", bg="#df2020", fg="white", font=("Arial", 11, "bold"), height=2, command=abortar_giro_imediato)
btn_abortar.pack(fill="x", padx=10, pady=15)

# Barra de Status inferior
lbl_status = tk.Label(root, text="Aguardando conexão com o Arduino Nano...", bd=1, relief=tk.SUNKEN, anchor=tk.W, fg="orange")
lbl_status.pack(side=tk.BOTTOM, fill=tk.X)

if combo_portas['values']:
    combo_portas.current(0)

root.mainloop()
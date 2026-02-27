import keyboard
import time
import threading

# =========================== CONFIGURAÇÃO ============================================
# Segurar Q: quantas vezes por segundo a tecla P será "apertada"
VEZES_POR_SEGUNDO = 20
# Clicar X: atraso em segundos entre enviar T e enviar E (rápido = ex: 0.05 a 0.15)
ATRASO_T_PARA_E = 0.08
# =====================================================================================

intervalo = 1.0 / VEZES_POR_SEGUNDO
lock = threading.Lock()
evento_parar = threading.Event()
thread_atual = None


def loop_tecla():
    while True:
        if evento_parar.is_set():
            evento_parar.clear()
            return
        try:
            keyboard.press_and_release("p")
        except Exception:
            pass
        if evento_parar.wait(intervalo):
            evento_parar.clear()
            return


def ao_pressionar_q(e):
    global thread_atual
    with lock:
        if thread_atual is not None and thread_atual.is_alive():
            return
        evento_parar.clear()
        thread_atual = threading.Thread(target=loop_tecla, daemon=True)
        thread_atual.start()


def ao_soltar_q(e):
    with lock:
        evento_parar.set()


def sequencia_t_depois_e():
    try:
        keyboard.press_and_release("t")
        time.sleep(ATRASO_T_PARA_E)
        keyboard.press_and_release("e")
    except Exception:
        pass


def ao_pressionar_x(e):
    threading.Thread(target=sequencia_t_depois_e, daemon=True).start()


def main():
    print("=" * 50)
    print("  MACRO - Segure Q → repete P  |  Clique X → T depois E")
    print("=" * 50)
    print(f"  Q: {VEZES_POR_SEGUNDO} P/s")
    print(f"  X: T → (espera {ATRASO_T_PARA_E}s) → E")
    print("  Sair: Ctrl+C no terminal")
    print("=" * 50)
    
    keyboard.on_press_key("q", ao_pressionar_q, suppress=False)
    keyboard.on_release_key("q", ao_soltar_q, suppress=False)
    keyboard.on_press_key("x", ao_pressionar_x, suppress=False)
    
    try:
        keyboard.wait()
    except KeyboardInterrupt:
        print("\n\nMacro encerrado.")


if __name__ == "__main__":
    main()

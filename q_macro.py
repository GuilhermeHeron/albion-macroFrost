import time

import keyboard

TARGET_HZ = 40
INTERVAL = 1.0 / TARGET_HZ
POLL_IDLE = 0.01


def main() -> None:
    print("Macro ativo. Segure Q para disparar ~40 Q/s. Ctrl+C para sair.")
    try:
        while True:
            if keyboard.is_pressed("q"):
                keyboard.press_and_release("q")
                time.sleep(INTERVAL)
            else:
                time.sleep(POLL_IDLE)
    except KeyboardInterrupt:
        print("\nEncerrado.")


if __name__ == "__main__":
    main()

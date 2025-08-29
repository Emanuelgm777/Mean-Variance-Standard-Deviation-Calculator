from mean_var_std import calculate

def demo():
    print("Ejemplo con [0,1,2,3,4,5,6,7,8]:")
    print(calculate([0,1,2,3,4,5,6,7,8]))

def run_tests_if_available():
    try:
        import importlib.util, subprocess, sys, os
        if os.path.exists("test_module.py"):
            print("\n-- Ejecutando tests (test_module.py) --")
            subprocess.check_call([sys.executable, "test_module.py"])
        else:
            print("\n(Info) No se encontró test_module.py, solo se ejecutó el ejemplo.")
    except subprocess.CalledProcessError as e:
        print("\n Tests fallaron. Revisa el output de arriba.")

if __name__ == "__main__":
    demo()
    run_tests_if_available()

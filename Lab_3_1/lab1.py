# run_all_diagrams.py
import subprocess
import sys
import os

def check_graphviz():
    """Проверка установки Graphviz"""
    try:
        result = subprocess.run(['dot', '-V'], capture_output=True, text=True)
        print(f"✓ Graphviz установлен: {result.stdout.split()[4]}")
        return True
    except FileNotFoundError:
        print("✗ Graphviz не найден. Установите Graphviz:")
        print("  Windows: скачайте с https://graphviz.org/download/")
        print("  Ubuntu/Debian: sudo apt-get install graphviz")
        print("  macOS: brew install graphviz")
        return False

def install_dependencies():
    """Установка необходимых библиотек"""
    try:
        import diagrams
        print("✓ Библиотека 'diagrams' уже установлена")
    except ImportError:
        print("Установка библиотеки 'diagrams'...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "diagrams"])
        print("✓ Библиотека 'diagrams' установлена")

def create_diagrams():
    """Создание всех диаграмм"""
    print("\n" + "="*60)
    print("СОЗДАНИЕ ДИАГРАММ IoT СИСТЕМЫ")
    print("="*60)
    
    # Импорт и запуск скриптов
    print("\n1. Создание Deployment-диаграммы...")
    exec(open('deployment_diagram.py').read())
    
    print("\n2. Создание State-диаграммы...")
    exec(open('state_diagram.py').read())
    
    print("\n" + "="*60)
    print("ДИАГРАММЫ УСПЕШНО СОЗДАНЫ!")
    print("="*60)
    print("\nСозданы файлы:")
    print("  • iot_deployment_diagram.png - Структурная схема развертывания")
    print("  • fog_state_diagram.png - Диаграмма состояний Fog-узла")
    print("\nОсобенности архитектуры:")
    print("  • 3 краевых устройства (Edge) с разными протоколами")
    print("  • 3 Fog-узла с балансировкой нагрузки")
    print("  • 1 облачный сервер с API Gateway")
    print("  • Межузловые связи между Fog-узлами")
    print("  • Сбалансированная архитектура с резервированием")

def main():
    """Основная функция"""
    print("ПОДГОТОВКА К СОЗДАНИЮ ДИАГРАММ")
    print("="*60)
    
    # Проверка зависимостей
    if not check_graphviz():
        sys.exit(1)
    
    install_dependencies()
    
    # Создание отдельных файлов
    with open('deployment_diagram.py', 'w', encoding='utf-8') as f:
        f.write(deployment_code)
    
    with open('state_diagram.py', 'w', encoding='utf-8') as f:
        f.write(state_code)
    
    # Запуск создания диаграмм
    create_diagrams()
    
    # Проверка существования файлов
    print("\n" + "="*60)
    print("ПРОВЕРКА СОЗДАННЫХ ФАЙЛОВ")
    print("="*60)
    
    files = ['iot_deployment_diagram.png', 'fog_state_diagram.png']
    for file in files:
        if os.path.exists(file):
            print(f"✓ {file} - создан успешно")
        else:
            print(f"✗ {file} - не найден")

if __name__ == "__main__":
    # Здесь нужно вставить код deployment_diagram.py и state_diagram.py
    deployment_code = """from diagrams import Diagram, Cluster, Edge
# ... (полный код deployment_diagram.py)
"""
    
    state_code = """from diagrams import Diagram, Cluster, Edge
# ... (полный код state_diagram.py)
"""
    
    main()